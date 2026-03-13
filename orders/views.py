from rest_framework.views import APIView
from rest_framework.response import Response
from cart.models import Cart
from .models import Order, OrderItem
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


# API order creation
class CreateOrder(APIView):

    def post(self, request):

        cart_items = Cart.objects.filter(user=request.user)

        if not cart_items.exists():
            return Response({"error": "Cart is empty"})

        total = sum(item.total_price() for item in cart_items)

        order = Order.objects.create(
            user=request.user,
            total_price=total
        )

        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                food=item.food,
                quantity=item.quantity,
                price=item.food.price
            )

        cart_items.delete()

        return Response({"message": "Order placed successfully"})


# Checkout page
@login_required
def checkout(request):

    cart_items = Cart.objects.filter(user=request.user)

    if not cart_items.exists():
        return redirect('view_cart')

    total = sum(item.food.price * item.quantity for item in cart_items)

    if request.method == "POST":

        order = Order.objects.create(
            user=request.user,
            total_price=total
        )

        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                food=item.food,
                quantity=item.quantity,
                price=item.food.price
            )

        cart_items.delete()

        return redirect('order_history')

    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total': total
    })


# Order history page
@login_required
def order_history(request):

    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'order_history.html', {
        'orders': orders
    })
