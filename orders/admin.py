from django.contrib import admin
from .models import Order, Notification, OrderStatusHistory


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "order_type", "status", "scheduled_date", "scheduled_time", "created_at")
    list_filter = ("order_type", "status", "scheduled_date")
    search_fields = ("user__username", "details")


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("user", "title", "read", "created_at")
    list_filter = ("read", "created_at")
    search_fields = ("user__username", "title", "message")


@admin.register(OrderStatusHistory)
class OrderStatusHistoryAdmin(admin.ModelAdmin):
    list_display = ("order", "old_status", "new_status", "changed_at", "note")
    list_filter = ("old_status", "new_status", "changed_at")
