from django.contrib import admin
from django.urls import path, include
from restaurant.views import home, food_list
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

    # Admin
    path('admin/', admin.site.urls),

    # Website pages
    path('', home, name='home'),
    path('foods/', food_list, name='foods'),

    # Cart pages
    path('cart/', include('cart.urls')),

    path('orders/', include('orders.urls')),



    # User pages   
    path('users/', include('users.urls')),

    # API endpoints
    path('api/', include('restaurant.urls')),
    path('api/orders/', include('orders.urls')),

]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)