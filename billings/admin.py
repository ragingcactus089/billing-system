from django.contrib import admin
from .models import Purchase, PurchaseItem, Denomination


admin.site.register(Purchase)
admin.site.register(PurchaseItem)
admin.site.register(Denomination)