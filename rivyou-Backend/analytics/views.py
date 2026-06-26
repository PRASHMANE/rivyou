from django.shortcuts import render

# Create your views here.
from django.contrib.auth.models import User
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from products.models import (
    Product,
    SearchHistory
)

from django.db.models import Count


class DashboardAnalytics(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        popular = (
            SearchHistory.objects
            .values("query")
            .annotate(
                count=Count("query")
            )
            .order_by("-count")[:10]
        )

        data = {

            "total_products":
            Product.objects.count(),

            "total_users":
            User.objects.count(),

            "total_searches":
            SearchHistory.objects.count(),

            "popular_searches":
            list(popular)

        }

        return Response(data)