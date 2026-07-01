import io
import os
import uuid

import requests
from PIL import Image
from django.conf import settings
from django.core.files.base import ContentFile


class ImageService:

    @staticmethod
    def download_image(url: str, timeout: int = 10) -> bytes | None:
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()
            return response.content
        except requests.RequestException as e:
            print(f"Помилка завантаження {url}: {e}")
            return None

    @staticmethod
    def compress_image(raw_bytes: bytes, size=(800, 800), quality: int = 85):
        """
        Стискає байти зображення, конвертує в WEBP.
        Повертає (ContentFile, згенероване_ім'я_файлу).
        """
        image = Image.open(io.BytesIO(raw_bytes)).convert("RGB")
        image.thumbnail(size, Image.LANCZOS)

        uid = str(uuid.uuid4())[:10]
        image_name = f"{uid}.webp"

        output = io.BytesIO()
        image.save(output, format="WEBP", quality=quality)
        output.seek(0)

        return ContentFile(output.getvalue()), image_name

    @classmethod
    def save_image(
        cls,
        url: str,
        folder: str,
        filename: str | None = None,
        size=(800, 800),
        image_field=None,
    ):
        """
        Повний цикл: download -> compress -> save.

        Два режими:
        - image_field переданий (ImageField, напр. ProductImage.image) ->
          зберігає через Django Storage, повертає True/False.
        - image_field=None -> пише файл напряму у MEDIA_ROOT/{folder}/,
          повертає ім'я файлу (для CharField, напр. Category.image) або None.
        """
        raw_bytes = cls.download_image(url)
        if raw_bytes is None:
            return False if image_field is not None else None

        content, generated_name = cls.compress_image(raw_bytes, size=size)
        final_name = filename or generated_name

        if image_field is not None:
            image_field.save(final_name, content, save=True)
            return True

        dir_path = os.path.join(settings.IMAGES_ROOT, folder)
        os.makedirs(dir_path, exist_ok=True)
        full_path = os.path.join(dir_path, final_name)
        with open(full_path, "wb") as f:
            f.write(content.read())

        return final_name

    @staticmethod
    def delete_image(folder: str, filename: str):
        """Видаляє файл із диску MEDIA_ROOT/{folder}/{filename}, якщо існує."""
        if not filename:
            return
        path = os.path.join(settings.IMAGES_ROOT, folder, filename)
        if os.path.exists(path):
            os.remove(path)