from products.models import Product


class ProductSearchService:

    @staticmethod
    def search(
        query,
        limit=20,
        category_filter=None
    ):

        query = query.lower().strip()

        products = Product.objects.all()

        if category_filter:
            products = products.filter(
                category__iexact=category_filter
            )

        results = []

        for product in products:

            score = 0
            reason = None

            category = product.category.lower()

            tags = [
                tag.lower()
                for tag in product.tags
            ]

            product_name = (
                product.product_name.lower()
            )

            description = (
                product.product_description.lower()
            )

            # --------------------
            # Tier 1
            # Category Match
            # --------------------

            if query in category:

                score = 0.90

                tag_bonus = sum(
                    1 for tag in tags
                    if query in tag
                ) * 0.01

                score += tag_bonus

                reason = "Category Match"

            # --------------------
            # Tier 2
            # Exact Tag Match
            # --------------------

            elif query in tags:

                score = 0.75

                reason = (
                    "Exact Tag Match"
                )

            # --------------------
            # Tier 2.5
            # Partial Tag Match
            # --------------------

            elif any(
                query in tag
                for tag in tags
            ):

                score = 0.65

                reason = (
                    "Partial Tag Match"
                )

            # --------------------
            # Tier 3
            # Name Match
            # --------------------

            elif query in product_name:

                score = 0.50

                reason = (
                    "Name Match"
                )

            # --------------------
            # Tier 3
            # Description Match
            # --------------------

            elif query in description:

                score = 0.40

                reason = (
                    "Description Match"
                )

            if score > 0:

                results.append({

                    "id": product.id,

                    "product_name":
                    product.product_name,

                    "category":
                    product.category,

                    "tags":
                    product.tags,

                    "relevance_score":
                    round(score, 2),

                    "rank_reason":
                    reason
                })

        results.sort(
            key=lambda x:
            x["relevance_score"],
            reverse=True
        )

        return results[:limit]