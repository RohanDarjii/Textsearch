# products/management/commands/generate_fake_products.py
from django.core.management.base import BaseCommand
from faker import Faker
import random
from textsearch.models import Product

class Command(BaseCommand):
    help = "Generate fake products for Product model"

    def handle(self, *args, **kwargs):
        fake = Faker()

        Product.objects.all().delete()  # optional

        products = []
        for i in range(1, 10001):  # create 1000 products
            products.append(
                Product(
                    product_id=i,
                    title=fake.sentence(nb_words=3),
                    description=fake.text(max_nb_chars=200),
                    price=round(random.uniform(10, 5000), 2),
                    discount_percentage=round(random.uniform(0, 50), 2),
                    rating=round(random.uniform(1, 5), 1),
                    stock=random.randint(0, 1000),
                    brand=fake.company(),
                    category=random.choice([
                        "electronics",
                        "fashion",
                        "grocery",
                        "beauty",
                        "home",
                        "sports",
                    ]),
                )
            )

        Product.objects.bulk_create(products)

        self.stdout.write(
            self.style.SUCCESS("100 fake products created successfully")
        )
