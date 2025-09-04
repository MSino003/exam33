from django import forms
from .models import Product, CartItem

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "description", "price", "image"]

class CartAddForm(forms.ModelForm):
    class Meta:
        model = CartItem
        fields = ["quantity"]

class CheckoutForm(forms.Form):
    confirm = forms.BooleanField(label="Подтвердить заказ")
