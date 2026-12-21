from django import forms

from .models import Order


class CheckoutForm(forms.Form):
    customer_name = forms.CharField(max_length=120, label="Full name")
    phone = forms.CharField(max_length=20)
    email = forms.EmailField(required=False)
    address = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}), label="Delivery address")
    city = forms.CharField(max_length=80, required=False)
    payment_method = forms.ChoiceField(choices=Order.PaymentMethod.choices, widget=forms.RadioSelect, initial=Order.PaymentMethod.COD)
    note = forms.CharField(widget=forms.Textarea(attrs={"rows": 2}), required=False, label="Order note (optional)")
