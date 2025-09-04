
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.urls import reverse

from server import settings
from .forms import RegisterForm, LoginForm

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            send_mail(
                subject="Добро пожаловать!",
                message="Вы успешно зарегистрировались на сайте.",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=True,
            )
            messages.success(request, "Регистрация успешна. Теперь войдите.")
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "register.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.cleaned_data["user"]
            login(request, user)
            send_mail(
                subject="Вход в аккаунт",
                message="В ваш аккаунт только что выполнен вход.",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=True,
            )
            messages.success(request, "Вы вошли в систему.")
            return redirect("home")
    else:
        form = LoginForm()
    return render(request, "login.html", {"form": form})

@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "Вы вышли из системы.")
    return redirect("login")

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm
from shop.models import *

@login_required
def profile_view(request):
    profile = request.user.profile
    orders = Order.objects.filter(user=request.user).prefetch_related("items")
    viewed = ProductViewHistory.objects.filter(user=request.user).select_related("product")
    return render(request, "profile.html", {
        "profile": profile,
        "orders": orders,
        "viewed": viewed,
    })


@login_required
def profile_edit_view(request):
    profile = request.user.profile
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("profile") 
    else:
        form = ProfileForm(instance=profile)

    return render(request, "profile_edit.html", {"form": form})

