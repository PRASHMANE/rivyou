from django.test import TestCase

from products.models import Product

from products.services.search_service import (
    ProductSearchService
)



class ProductSearchTests(TestCase):

    def setUp(self):

        Product.objects.create(
            product_name="Samsung Galaxy S24",
            product_description="Flagship phone",
            category="Smartphones",
            tags=["5g", "camera"]
        )

        Product.objects.create(
            product_name="USB Charger",
            product_description="Fast charger",
            category="Chargers",
            tags=["smartphone"]
        )


    def test_category_match_ranked_first(self):

        results = ProductSearchService.search(
            "smartphone"
        )

        first_result = results[0]

        self.assertEqual(
            first_result["category"],
            "Smartphones"
        )


    def test_tag_match_found(self):

        results = ProductSearchService.search(
            "smartphone"
        )

        categories = [
            result["category"]
            for result in results
        ]

        self.assertIn(
            "Chargers",
            categories
        )


    def test_no_results(self):

        results = ProductSearchService.search(
            "abcdefghxyz"
        )

        self.assertEqual(
            len(results),
            0
        )