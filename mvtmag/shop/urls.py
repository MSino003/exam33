from django.urls import path
from . import views

urlpatterns = [
   
    path("", views.home, name="home"),

    path("products/", views.product_list, name="product_list"),
    path("products/<int:pk>/", views.product_detail, name="product_detail"),
    path("products/add/", views.product_create, name="product_create"),     
    path("products/<int:pk>/edit/", views.product_update, name="product_update"),  
    path("products/<int:pk>/delete/", views.product_delete, name="product_delete"), 

  
    path("cart/", views.cart_view, name="cart_view"),
    path("cart/add/<int:pk>/", views.add_to_cart, name="add_to_cart"),
    path("cart/remove/<int:pk>/", views.remove_from_cart, name="remove_from_cart"),
    path("cart/update/<int:pk>/", views.update_cart_item, name="update_cart_item"),
   
    path("checkout/", views.checkout, name="checkout"),
    path("orders/", views.order_history, name="order_history"),

    path("history/", views.view_history, name="view_history"),
]
