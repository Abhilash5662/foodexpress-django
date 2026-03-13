from rest_framework import generics
from .models import Food, Category
from .serializers import FoodSerializer, CategorySerializer
from django.shortcuts import render


# Home Page
def home(request):

    query = request.GET.get('q')

    if query:
        foods = Food.objects.filter(name__icontains=query)
    else:
        foods = Food.objects.all()

    categories = Category.objects.all()

    return render(request, 'home.html', {
        'foods': foods,
        'categories': categories,
        'query': query
    })


# Food Menu Page with category filter
def food_list(request):

    category_id = request.GET.get('category')

    if category_id:
        foods = Food.objects.filter(category_id=category_id)
    else:
        foods = Food.objects.all()

    categories = Category.objects.all()

    return render(request, 'food_list.html', {
        'foods': foods,
        'categories': categories
    })


# API for foods
class FoodListView(generics.ListAPIView):

    queryset = Food.objects.all()
    serializer_class = FoodSerializer


# API for categories
class CategoryListView(generics.ListAPIView):

    queryset = Category.objects.all()
    serializer_class = CategorySerializer