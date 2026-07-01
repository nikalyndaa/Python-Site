import json
from pathlib import Path

FIXTURES_DIR = Path(__file__).resolve().parent.parent / "fixtures"


class JsonService:
    """Читає seed-дані з JSON-файлів у products/fixtures/."""

    @staticmethod
    def _load(filename: str) -> list[dict]:
        path = FIXTURES_DIR / filename
        with open(path, encoding="utf-8") as f:
            return json.load(f)

    @classmethod
    def load_categories(cls) -> list[dict]:
        return cls._load("categories.json")

    @classmethod
    def load_products(cls) -> list[dict]:
        return cls._load("products.json")

    @classmethod
    def load_product_images(cls) -> list[dict]:
        return cls._load("product_images.json")