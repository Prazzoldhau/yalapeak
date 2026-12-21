from django.contrib import admin

from .models import Order, OrderItem, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "tier", "resistance", "price", "reviews_count", "is_active", "sort_order")
    list_filter = ("tier", "is_active")
    search_fields = ("name",)
    ordering = ("sort_order", "name")


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "product_name", "unit_price", "quantity")
    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("order_number", "customer_name", "phone", "status", "payment_method", "total", "created_at")
    list_filter = ("status", "payment_method")
    search_fields = ("order_number", "customer_name", "phone", "email")
    readonly_fields = ("order_number", "total", "created_at")
    inlines = [OrderItemInline]
