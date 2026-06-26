import csv

from django.core.management.base import BaseCommand

from products.models import Product


class Command(BaseCommand):
    help = "Import products from CSV"

    def add_arguments(self, parser):
        parser.add_argument(
            "csv_file",
            type=str
        )

    def handle(self, *args, **options):

        csv_file = options["csv_file"]

        created_count = 0

        with open(csv_file, newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row in reader:

                tags = []

                if row.get("tags"):
                    tags = [
                        tag.strip()
                        for tag in row["tags"].split(",")
                    ]

                Product.objects.create(
                    product_name=row["product_name"],
                    product_description=row["product_description"],
                    category=row["category"],
                    tags=tags
                )

                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"{created_count} products imported successfully."
            )
        )