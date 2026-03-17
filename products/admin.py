from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("product_id", "name", "available_stock", "unit_price", "tax_percentage")
    search_fields = ("product_id", "name")