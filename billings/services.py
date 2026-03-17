from products.models import Product
from .models import Purchase, PurchaseItem, Denomination
import math
from django.core.mail import send_mail
import threading


def calculate_item_total(product, quantity):
    """
    Calculate subtotal, tax amount and total for a single product
    """

    subtotal = product.unit_price * quantity
    tax_amount = subtotal * (product.tax_percentage / 100)
    total = subtotal + tax_amount

    return {
        "subtotal": subtotal,
        "tax_amount": tax_amount,
        "total": total
    }


def calculate_bill(items):
    """
    Calculate total bill for all items
    """

    bill_subtotal = 0
    bill_tax = 0
    bill_total = 0

    calculated_items = []

    for item in items:

        product = Product.objects.filter(product_id=item["product_id"]).first()

        if not product:
            raise ValueError(f"Product not found: {item['product_id']}")

        quantity = int(item["quantity"])

        if quantity > product.available_stock:
            raise ValueError(f"Not enough stock for {product.name}")

        result = calculate_item_total(product, quantity)

        bill_subtotal += result["subtotal"]
        bill_tax += result["tax_amount"]
        bill_total += result["total"]

        calculated_items.append({
            "product": product,
            "quantity": quantity,
            "unit_price": product.unit_price,
            "tax_percentage": product.tax_percentage,
            "subtotal": result["subtotal"],
            "tax_amount": result["tax_amount"],
            "total": result["total"]
        })

    return bill_total, calculated_items


def calculate_change(balance_amount, available_notes):

    denominations = Denomination.objects.all().order_by("-value")

    change = {}
    remaining = int(balance_amount)

    for d in denominations:

        value = d.value
        available_count = available_notes.get(str(value), 0)

        if remaining <= 0:
            break

        needed = remaining // value
        give = min(needed, available_count)

        if give > 0:
            change[value] = give
            remaining -= value * give

    return change, remaining

def create_purchase(customer_email, items, paid_amount, available_notes):
    """
    Main billing function
    """

    total_bill, calculated_items = calculate_bill(items)

    if paid_amount < total_bill:
        raise ValueError("Paid amount is less than total bill")

    # Round bill for denomination calculation
    rounded_total = math.floor(total_bill)

    balance = int(paid_amount - rounded_total)

    change, remaining = calculate_change(balance, available_notes)

    purchase = Purchase.objects.create(
        customer_email=customer_email,
        total_amount=total_bill,
        paid_amount=paid_amount,
        balance_amount=balance
    )

    for item in calculated_items:

        PurchaseItem.objects.create(
            purchase=purchase,
            product=item["product"],
            quantity=item["quantity"],
            unit_price=item["unit_price"],
            tax_percentage=item["tax_percentage"],
            subtotal=item["subtotal"],
            tax_amount=item["tax_amount"],
            total=item["total"]
        )
        product = item["product"]
        product.available_stock -= item["quantity"]
        product.save()

    return purchase, change, remaining

def send_bill_email(to_email, purchase):
    subject = "Your Billing Receipt"

    message = f"""
Hello,

Your bill has been generated.

Total Amount: ₹{purchase.total_amount}
Paid Amount: ₹{purchase.paid_amount}
Balance Returned: ₹{purchase.balance_amount}

Thank you!
"""

    send_mail(
        subject,
        message,
        None,
        [to_email],
        fail_silently=False,
    )

def send_email_async(to_email, purchase):
    thread = threading.Thread(
        target=send_bill_email,
        args=(to_email, purchase)
    )
    thread.start()