from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),                # Django admin
    path('cars/', include('cars.urls')),            # Cars app routes
    path('', views.home, name='home'),              # Home page
    path('accounts/', include('django.contrib.auth.urls')), # Login/logout/password reset
    path('services/', include('services.urls')),
    path('orders/', include('orders.urls')),
    path('users/', include('users.urls')),
]