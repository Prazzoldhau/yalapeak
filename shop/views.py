from django.shortcuts import render

from .models import Product


def home(request):
    products = Product.objects.filter(is_active=True)
    cart_count = request.session.get("cart_count", 0)
    return render(request, "shop/home.html", {"products": products, "cart_count": cart_count})
