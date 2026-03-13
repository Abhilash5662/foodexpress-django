from django.urls import path
from .views import AddToCart
from . import views

urlpatterns = [

    # Cart page
    path('', views.view_cart, name='view_cart'),

    # Add to cart (website)
    path('add/<int:food_id>/', views.add_to_cart, name='add_to_cart'),

    # Remove item
    path('remove/<int:cart_id>/', views.remove_from_cart, name='remove_from_cart'),

    # Increase quantity
    path('increase/<int:cart_id>/', views.increase_quantity, name='increase_quantity'),

    # Decrease quantity
    path('decrease/<int:cart_id>/', views.decrease_quantity, name='decrease_quantity'),

    # API endpoint
    path('api/add/', AddToCart.as_view(), name='api_add_to_cart'),

]