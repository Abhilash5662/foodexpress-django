from django.contrib import admin
from .models import Category, Food

class FoodAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category', 'available')
    list_filter = ('category', 'available')
    search_fields = ('name',)

admin.site.register(Category)
admin.site.register(Food, FoodAdmin)