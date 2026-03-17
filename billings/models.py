from django.db import models
from products.models import Product


class Purchase(models.Model):
    customer_email = models.EmailField()
    total_amount = models.FloatField()
    paid_amount = models.FloatField()
    balance_amount = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_email} - {self.created_at}"


class PurchaseItem(models.Model):
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    quantity = models.PositiveIntegerField()

    unit_price = models.FloatField()
    tax_percentage = models.FloatField()

    subtotal = models.FloatField()
    tax_amount = models.FloatField()
    total = models.FloatField()

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"


class Denomination(models.Model):
    value = models.IntegerField(unique=True)

    def __str__(self):
        return str(self.value)