from django.urls import path
from . import views

urlpatterns = [
    path('', views.service_menu, name='service_menu'),
    path('book/', views.book_online, name='book_online'),
    path('parts/', views.order_parts, name='order_parts'),
    path('sell/', views.sell_car, name='sell_car'),
    path('wash/', views.car_wash, name='car_wash'),
    
]