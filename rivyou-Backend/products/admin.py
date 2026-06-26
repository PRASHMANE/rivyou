from django.contrib import admin
from .models import Product, SearchHistory


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "product_name",
        "category",
        "created_at",
    )

    search_fields = (
        "product_name",
        "category",
    )

    list_filter = (
        "category",
    )


@admin.register(SearchHistory)
class SearchHistoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "query",
        "searched_at",
    )

    search_fields = (
        "query",
        "user__username",
    )

    list_filter = (
        "searched_at",
    )