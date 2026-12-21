from django.contrib import admin

from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "tier", "resistance", "price", "reviews_count", "is_active", "sort_order")
    list_filter = ("tier", "is_active")
    search_fields = ("name",)
    ordering = ("sort_order", "name")
