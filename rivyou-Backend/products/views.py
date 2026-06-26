from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response

from .services.search_service import (
    ProductSearchService
)

from django.shortcuts import get_object_or_404

from .models import Product
from .serializers import ProductSerializer

from rest_framework.permissions import IsAdminUser

from .tasks import save_search_history



class ProductSearchView(APIView):

    def get(self, request):

        query = request.GET.get("q")


        if not query:

            return Response(
                {
                    "error":
                    "Query parameter required"
                },
                status=400
            )


        if request.user.is_authenticated:
            save_search_history.delay(
                request.user.id,
                query
            )

        limit = int(
            request.GET.get(
                "limit",
                20
            )
        )

        category_filter = (
            request.GET.get(
                "category_filter"
            )
        )

        results = (
            ProductSearchService.search(
                query=query,
                limit=limit,
                category_filter=category_filter
            )
        )

        return Response({
            "query": query,
            "total_results":
            len(results),
            "results": results
        })


class ProductDetailView(APIView):

    def get(self, request, product_id):

        product = get_object_or_404(
            Product,
            id=product_id
        )

        serializer = ProductSerializer(
            product
        )

        return Response(
            serializer.data
        )


class ProductCategoryView(APIView):

    def get(self, request, category):

        products = Product.objects.filter(
            category__iexact=category
        )

        serializer = ProductSerializer(
            products,
            many=True
        )

        return Response({
            "category": category,
            "count": products.count(),
            "results": serializer.data
        })

class ProductCreateView(APIView):

    permission_classes = [IsAdminUser]

    def post(self, request):

        serializer = ProductSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        serializer.save()

        return Response(
            serializer.data,
            status=201
        )
