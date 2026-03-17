from django.db import models

# Create your models here.


class Product(models.Model):
    product_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=255)
    available_stock = models.PositiveIntegerField(default=0)
    unit_price = models.FloatField()
    tax_percentage = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.product_id})"