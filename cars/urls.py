from django.urls import path
from . import views

urlpatterns = [
    path('', views.car_list, name='car_list'),   # /cars/
    path('garage/', views.my_garage, name='my_garage'),
    path('add/', views.add_car, name='add_car'), # /cars/add/
    path('<int:car_id>/actions/', views.car_actions, name='car_actions'),
    path('used/', views.used_car_list, name='used_car_list'),
    path('used/<int:used_car_id>/test-drive/', views.book_test_drive, name='book_test_drive'),
]