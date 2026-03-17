from django.urls import path
from . import views

app_name = "billings"

urlpatterns = [
    path("", views.billing_page, name="billing_page"),
    path("history/", views.purchase_history, name="purchase_history"),
    path("purchase/<int:purchase_id>/", views.purchase_detail, name="purchase_detail"),
]