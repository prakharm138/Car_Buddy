from django.contrib import admin
from .models import Car, UsedCar, TestDriveBooking


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("brand", "model", "year", "price", "owner")
    search_fields = ("brand", "model", "owner__username")


@admin.register(UsedCar)
class UsedCarAdmin(admin.ModelAdmin):
    list_display = ("brand", "model", "year", "price", "city", "is_available")
    list_filter = ("city", "fuel_type", "transmission", "is_available")
    search_fields = ("brand", "model", "city")


@admin.register(TestDriveBooking)
class TestDriveBookingAdmin(admin.ModelAdmin):
    list_display = ("full_name", "used_car", "contact_number", "preferred_date", "preferred_time", "created_at")
    list_filter = ("preferred_date", "created_at")
    search_fields = ("full_name", "contact_number", "used_car__brand", "used_car__model")
