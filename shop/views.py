from decimal import Decimal

from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from . import cart as cart_utils
from .forms import CheckoutForm
from .models import Order, OrderItem, Product


def home(request):
    products = Product.objects.filter(is_active=True)
    return render(request, "shop/home.html", {"products": products})


@require_POST
def add_to_cart(request):
    product = get_object_or_404(Product, pk=request.POST.get("product_id"), is_active=True)
    cart_utils.add(request, product, 1)
    messages.success(request, f"Added {product.name} to your cart.")
    return redirect(request.META.get("HTTP_REFERER") or reverse("home"))


def view_cart(request):
    items = cart_utils.items(request)
    total = sum((i["subtotal"] for i in items), Decimal("0"))
    return render(request, "shop/cart.html", {"items": items, "total": total})


@require_POST
def update_cart(request):
    try:
        quantity = max(0, min(99, int(request.POST.get("quantity", 1))))
    except (TypeError, ValueError):
        quantity = 1
    cart_utils.set_quantity(request, request.POST.get("product_id"), quantity)
    return redirect("view_cart")


@require_POST
def remove_from_cart(request):
    cart_utils.remove(request, request.POST.get("product_id"))
    return redirect("view_cart")


def checkout(request):
    items = cart_utils.items(request)
    if not items:
        messages.info(request, "Your cart is empty.")
        return redirect("home")
    total = sum((i["subtotal"] for i in items), Decimal("0"))

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # Re-read the cart right before saving, so a change made in another tab since this
            # page loaded can't let the order get saved against a total that's gone stale.
            items = cart_utils.items(request)
            if not items:
                messages.info(request, "Your cart is empty.")
                return redirect("home")
            total = sum((i["subtotal"] for i in items), Decimal("0"))
            with transaction.atomic():
                order = Order.objects.create(
                    customer_name=form.cleaned_data["customer_name"],
                    phone=form.cleaned_data["phone"],
                    email=form.cleaned_data["email"],
                    address=form.cleaned_data["address"],
                    city=form.cleaned_data["city"],
                    note=form.cleaned_data["note"],
                    payment_method=form.cleaned_data["payment_method"],
                    total=total,
                )
                OrderItem.objects.bulk_create(
                    OrderItem(
                        order=order,
                        product=i["product"],
                        product_name=i["product"].name,
                        unit_price=i["product"].price,
                        quantity=i["quantity"],
                    )
                    for i in items
                )
            cart_utils.clear(request)
            return redirect("order_confirmation", order_number=order.order_number)
    else:
        form = CheckoutForm()

    return render(request, "shop/checkout.html", {"form": form, "items": items, "total": total})


def order_confirmation(request, order_number):
    order = get_object_or_404(Order, order_number=order_number)
    return render(request, "shop/order_confirmation.html", {"order": order})
