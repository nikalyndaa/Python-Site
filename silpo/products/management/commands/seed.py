from django.core.management.base import BaseCommand
from products.services.seed_service import SeedService


class Command(BaseCommand):
    help = "Заповнює базу категоріями, продуктами та фото продуктів"

    def add_arguments(self, parser):
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Очистити існуючі дані перед seed",
        )

    def handle(self, *args, **options):
        service = SeedService()

        if options["clear"]:
            service.clear()

        self.stdout.write(self.style.SUCCESS("🚀 Запуск seed..."))
        service.run()
        self.stdout.write(self.style.SUCCESS("Seed завершено!"))