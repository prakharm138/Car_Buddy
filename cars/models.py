from django.db import models
from django.db import models
from users.models import User

class Car(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    brand = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    resale_value = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"


class UsedCar(models.Model):
    brand = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    year = models.PositiveIntegerField()
    kilometers = models.PositiveIntegerField()
    fuel_type = models.CharField(max_length=20)
    transmission = models.CharField(max_length=20)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    city = models.CharField(max_length=50)
    is_available = models.BooleanField(default=True)

    class Meta:
        indexes = [
            models.Index(fields=["city", "fuel_type"]),
            models.Index(fields=["price", "year"]),
            models.Index(fields=["is_available"]),
        ]

    def __str__(self):
        return f"{self.brand} {self.model} - {self.city}"


class TestDriveBooking(models.Model):
    used_car = models.ForeignKey(UsedCar, on_delete=models.CASCADE, related_name="test_drives")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=20)
    preferred_date = models.DateField()
    preferred_time = models.TimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["preferred_date", "preferred_time"]),
            models.Index(fields=["user"]),
        ]

    def __str__(self):
        return f"{self.full_name} - {self.used_car}"
