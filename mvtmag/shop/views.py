from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import *
from .forms import *

def is_admin(user):
    return user.is_staff

def home(request):
    return render(request, "home.html")


def product_list(request):
    products = Product.objects.all()
    return render(request, "product_list.html", {"products": products})


@login_required
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    ProductViewHistory.objects.create(user=request.user, product=product)

    form = CartAddForm()
    return render(request, "product_detail.html", {"product": product, "form": form})

@user_passes_test(is_admin)
def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Товар успешно добавлен!")
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "product_create.html", {"form": form})

@user_passes_test(is_admin)
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Товар обновлен!")
            return redirect("product_list")
    else:
        form = ProductForm(instance=product)
    return render(request, "product_edit.html", {"form": form})


@user_passes_test(is_admin)
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    messages.success(request, "Товар удален!")
    return redirect("product_list")


@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart_item, created = CartItem.objects.get_or_create(user=request.user, product=product)

    if request.method == "POST":
        form = CartAddForm(request.POST, instance=cart_item)
        if form.is_valid():
            cart_item.quantity = form.cleaned_data["quantity"]
            cart_item.save()
            return redirect("cart_view")
    else:
        form = CartAddForm(instance=cart_item)

    return render(request, "product_detail.html", {"product": product, "form": form})


@login_required
def remove_from_cart(request, pk):
    item = get_object_or_404(CartItem, product_id=pk, user=request.user)
    item.delete()
    messages.success(request, "Товар удален из вашей корзины.")
    return redirect("cart_view")

@login_required
def update_cart_item(request, pk):
    item = get_object_or_404(CartItem, pk=pk, user=request.user)
    if request.method == "POST":
        form = CartAddForm(request.POST, instance=item)
        if form.is_valid():
            item.quantity = form.cleaned_data["quantity"]
            item.save()
            messages.success(request, "Количество обновлено!")
            return redirect("cart_view")
    else:
        form = CartAddForm(instance=item)

    return render(request, "update_cart_item.html", {"form": form, "item": item})




@login_required
def cart_view(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total = sum(item.product.price * item.quantity for item in cart_items)
    return render(request, "cart.html", {"cart_items": cart_items, "total": total})


@login_required
def checkout(request):
    cart_items = CartItem.objects.filter(user=request.user)
    if not cart_items:
        return redirect("cart_view")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid() and form.cleaned_data["confirm"]:
            order = Order.objects.create(user=request.user)
            for item in cart_items:
                OrderItem.objects.create(order=order, product=item.product, quantity=item.quantity)
            cart_items.delete()
            return redirect("order_history")
    else:
        form = CheckoutForm()

    return render(request, "checkout.html", {"form": form, "cart_items": cart_items})


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "order_history.html", {"orders": orders})


@login_required
def view_history(request):
    history = ProductViewHistory.objects.filter(user=request.user).order_by("-viewed_at")
    return render(request, "view_history.html", {"history": history})
