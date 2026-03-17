from django.shortcuts import render, get_object_or_404, redirect
from .models import Purchase, Denomination
from .services import create_purchase
from products.models import Product
from .services import calculate_change
import math
from .services import send_email_async





def billing_page(request):
    """
    Display billing form and process bill generation
    """

    products = Product.objects.all()
    denominations = Denomination.objects.all().order_by("-value")
    

    if request.method == "POST":

        customer_email = request.POST.get("customer_email")
        paid_amount = request.POST.get("paid_amount")

        try:
            paid_amount = float(paid_amount)
        except (TypeError, ValueError):
            paid_amount = 0

        product_ids = request.POST.getlist("product_id")
        quantities = request.POST.getlist("quantity")

        items = []

        for pid, qty in zip(product_ids, quantities):

            if pid and qty:
                try:
                    qty = int(qty)
                except ValueError:
                    qty = 1

                items.append({
                    "product_id": pid,
                    "quantity": qty
                })

        # Collect available denominations
        available_notes = {}

        for d in denominations:
            count = request.POST.get(f"denomination_{d.value}", 0)

            try:
                available_notes[str(d.value)] = int(count)
            except ValueError:
                available_notes[str(d.value)] = 0
        print("AVAILABLE NOTES:", available_notes)

        try:

            purchase, change, remaining = create_purchase(
                customer_email,
                items,
                paid_amount,
                available_notes
            )


            send_email_async(customer_email, purchase)

            print("EMAIL TRIGGERED")

        except Exception as e:

            return render(request, "billing_form.html", {
                "products": products,
                "denominations": denominations,
                "error": str(e)
            })
        

        # Redirect to purchase detail page
        return redirect("billings:purchase_detail", purchase_id=purchase.id)

    return render(request, "billing_form.html", {
        "products": products,
        "denominations": denominations
    })


def purchase_history(request):

    email = request.GET.get("email")

    if email:
        purchases = Purchase.objects.filter(customer_email=email).order_by("-id")
    else:
        purchases = Purchase.objects.all().order_by("-id")

    return render(request, "purchase_history.html", {
        "purchases": purchases,
        "email": email
    })

def purchase_detail(request, purchase_id):

    purchase = get_object_or_404(Purchase, id=purchase_id)

    denominations = Denomination.objects.all().order_by("-value")

    # assume unlimited notes for display (or rebuild logic)
    available_notes = {str(d.value): 9999 for d in denominations}

    subtotal = sum([item.subtotal for item in purchase.items.all()])
    total_tax = sum(item.tax_amount for item in purchase.items.all())
    rounded_total = math.floor(purchase.total_amount)

    change, remaining = calculate_change(
        int(purchase.balance_amount),
        available_notes
    )

    return render(request, "purchase_detail.html", {
        "purchase": purchase,
        "change": change,
        "remaining": remaining,
        "subtotal":subtotal,
        "total_tax":total_tax,
        "rounded_total":rounded_total
    })