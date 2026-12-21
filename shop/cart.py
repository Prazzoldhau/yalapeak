"""Session-based cart: {str(product_id): quantity}. No account/login needed to shop."""

from decimal import Decimal

from .models import Product

SESSION_KEY = "cart"


def _raw(request):
    return request.session.get(SESSION_KEY, {})


def add(request, product, quantity=1):
    cart = _raw(request)
    key = str(product.id)
    cart[key] = cart.get(key, 0) + quantity
    request.session[SESSION_KEY] = cart
    request.session.modified = True


def set_quantity(request, product_id, quantity):
    cart = _raw(request)
    key = str(product_id)
    if quantity <= 0:
        cart.pop(key, None)
    else:
        cart[key] = quantity
    request.session[SESSION_KEY] = cart
    request.session.modified = True


def remove(request, product_id):
    cart = _raw(request)
    cart.pop(str(product_id), None)
    request.session[SESSION_KEY] = cart
    request.session.modified = True


def clear(request):
    request.session[SESSION_KEY] = {}
    request.session.modified = True


def items(request):
    """[{product, quantity, subtotal}, ...], silently dropping any entry whose product
    was deleted or deactivated after it was added to the cart."""
    cart = _raw(request)
    if not cart:
        return []
    ids = [int(k) for k in cart if k.isdigit()]
    by_id = {p.id: p for p in Product.objects.filter(id__in=ids, is_active=True)}
    result = []
    changed = False
    for key in list(cart):
        product = by_id.get(int(key)) if key.isdigit() else None
        if product is None:
            cart.pop(key, None)
            changed = True
            continue
        qty = cart[key]
        result.append({"product": product, "quantity": qty, "subtotal": product.price * qty})
    if changed:
        request.session[SESSION_KEY] = cart
        request.session.modified = True
    return result


def total_quantity(request):
    return sum(_raw(request).values())


def grand_total(request):
    return sum((i["subtotal"] for i in items(request)), Decimal("0"))
