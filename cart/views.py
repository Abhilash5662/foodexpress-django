from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Cart
from restaurant.models import Food
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


# Add to cart (Website)
@login_required
def add_to_cart(request, food_id):

    food = Food.objects.get(id=food_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        food=food
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect(request.META.get('HTTP_REFERER'))


# View cart page
@login_required
def view_cart(request):

    cart_items = Cart.objects.filter(user=request.user)

    total = 0

    for item in cart_items:
        total += item.food.price * item.quantity

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })


# Remove item
@login_required
def remove_from_cart(request, cart_id):

    cart_item = Cart.objects.get(id=cart_id)
    cart_item.delete()

    return redirect('view_cart')


# Increase quantity
@login_required
def increase_quantity(request, cart_id):

    cart_item = Cart.objects.get(id=cart_id)

    cart_item.quantity += 1
    cart_item.save()

    return redirect('view_cart')


# Decrease quantity
@login_required
def decrease_quantity(request, cart_id):

    cart_item = Cart.objects.get(id=cart_id)

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()

    return redirect('view_cart')


# API Add to cart
class AddToCart(APIView):

    def post(self, request):

        food_id = request.data.get('food_id')
        quantity = request.data.get('quantity', 1)

        food = Food.objects.get(id=food_id)

        cart_item, created = Cart.objects.get_or_create(
            user=request.user,
            food=food
        )

        if not created:
            cart_item.quantity += int(quantity)
            cart_item.save()
        else:
            cart_item.quantity = quantity
            cart_item.save()

        return Response({"message": "Item added to cart"})