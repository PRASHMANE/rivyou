# Create your models here.
from django.db import models
from django.contrib.auth.models import User


class Product(models.Model):
    product_name = models.CharField(
        max_length=255,
        db_index=True
    )

    product_description = models.TextField()

    category = models.CharField(
        max_length=100,
        db_index=True
    )

    tags = models.JSONField(
        default=list
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = "products"

        indexes = [
            models.Index(fields=["category"]),
            models.Index(fields=["product_name"]),
        ]

    def __str__(self):
        return self.product_name
    

class SearchHistory(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    query = models.CharField(
        max_length=255
    )

    searched_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.query}"