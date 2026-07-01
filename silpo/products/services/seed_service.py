from categories.models import Category
from products.models import Product, ProductImage
from products.services.image_service import ImageService
from products.services.json_service import JsonService


class SeedService:

    def run(self):
        self.seed_categories()
        self.seed_products()
        self.seed_images()

    #  КАТЕГОРІЇ 
    def seed_categories(self):
        if Category.objects.exists():
            print("Категорії вже є в базі, пропускаємо.")
            return

        for data in JsonService.load_categories():
            category = Category.objects.create(
                name=data["name"],
                slug=data["slug"],
                description=data.get("description", ""),
            )

            image_name = ImageService.save_image(
                url=data["image"],
                folder="categories",
                filename=f"{category.slug}.webp",
            )
            if image_name:
                category.image = image_name
                category.save(update_fields=["image"])

            print(f"Категорія '{category.name}' створена")

    #  ПРОДУКТИ 
    def seed_products(self):
        if Product.objects.exists():
            print("⏭️  Продукти вже є в базі, пропускаємо.")
            return

        for data in JsonService.load_products():
            try:
                category = Category.objects.get(slug=data["category_slug"])
            except Category.DoesNotExist:
                print(f"Категорія '{data['category_slug']}' не знайдена — пропускаємо '{data['name']}'")
                continue

            Product.objects.create(
                name=data["name"],
                slug=data["slug"],
                category=category,
                description=data.get("description", ""),
                price=data["price"],
            )
            print(f"🛒 Продукт '{data['name']}' створений")

    #  ФОТО ПРОДУКТІВ 
    def seed_images(self):
        if ProductImage.objects.exists():
            print("⏭️  Фото продуктів вже є в базі, пропускаємо.")
            return

        for item in JsonService.load_product_images():
            try:
                product = Product.objects.get(slug=item["product_slug"])
            except Product.DoesNotExist:
                print(f"Продукт '{item['product_slug']}' не знайдений — пропускаємо фото")
                continue

            for img in item["images"]:
                self._create_one_image(product, img["url"], img["priority"])

    def _create_one_image(self, product: Product, url: str, priority: int):
        product_image = ProductImage(product=product, priority=priority)

        success = ImageService.save_image(
            url=url,
            folder="products",
            image_field=product_image.image,
        )

        if success:
            print(f"Фото [{priority}] для '{product.name}' збережено")
        else:
            print(f"Фото [{priority}] для '{product.name}' не завантажено")

    #  ОЧИЩЕННЯ 
    def clear(self):
        print("Очищення існуючих даних...")
        for product_image in ProductImage.objects.all():
            ImageService.delete_image("products", product_image.image.name.split("/")[-1])
        for category in Category.objects.all():
            ImageService.delete_image("categories", category.image)

        ProductImage.objects.all().delete()
        Product.objects.all().delete()
        Category.objects.all().delete()
        print("Дані очищено")