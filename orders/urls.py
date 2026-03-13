from django.urls import path
from .views import CreateOrder
from . import views

urlpatterns = [
    path('create/', CreateOrder.as_view(), name='create_order'),
    path('checkout/', views.checkout, name='checkout'),
    path('history/', views.order_history, name='order_history'),
    
]