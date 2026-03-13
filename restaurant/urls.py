from django.urls import path
from .views import FoodListView,CategoryListView

urlpatterns = [
path('foods/',FoodListView.as_view()),
path('categories/',CategoryListView.as_view()),
]