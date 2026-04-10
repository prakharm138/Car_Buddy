from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_summary, name='order_summary'),
    path('notifications/', views.notifications_list, name='notifications_list'),
    path('notifications/<int:notification_id>/read/', views.mark_notification_read, name='mark_notification_read'),
    path('<int:order_id>/status/', views.update_order_status, name='update_order_status'),
]