from django.db import migrations


def seed_used_cars(apps, schema_editor):
    UsedCar = apps.get_model("cars", "UsedCar")

    sample_cars = [
        {
            "brand": "Maruti Suzuki",
            "model": "Baleno",
            "year": 2021,
            "kilometers": 38000,
            "fuel_type": "Petrol",
            "transmission": "Manual",
            "price": "645000.00",
            "city": "Bengaluru",
            "is_available": True,
        },
        {
            "brand": "Hyundai",
            "model": "Creta",
            "year": 2020,
            "kilometers": 52000,
            "fuel_type": "Diesel",
            "transmission": "Automatic",
            "price": "1125000.00",
            "city": "Mumbai",
            "is_available": True,
        },
        {
            "brand": "Tata",
            "model": "Nexon",
            "year": 2022,
            "kilometers": 27000,
            "fuel_type": "Petrol",
            "transmission": "Manual",
            "price": "895000.00",
            "city": "Pune",
            "is_available": True,
        },
        {
            "brand": "Mahindra",
            "model": "XUV300",
            "year": 2021,
            "kilometers": 34000,
            "fuel_type": "Diesel",
            "transmission": "Manual",
            "price": "980000.00",
            "city": "Delhi",
            "is_available": True,
        },
        {
            "brand": "Honda",
            "model": "City",
            "year": 2019,
            "kilometers": 61000,
            "fuel_type": "Petrol",
            "transmission": "Automatic",
            "price": "875000.00",
            "city": "Hyderabad",
            "is_available": True,
        },
    ]

    for car in sample_cars:
        UsedCar.objects.get_or_create(
            brand=car["brand"],
            model=car["model"],
            year=car["year"],
            city=car["city"],
            defaults=car,
        )


def unseed_used_cars(apps, schema_editor):
    UsedCar = apps.get_model("cars", "UsedCar")
    UsedCar.objects.filter(
        brand__in=["Maruti Suzuki", "Hyundai", "Tata", "Mahindra", "Honda"]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("cars", "0003_usedcar_testdrivebooking"),
    ]

    operations = [
        migrations.RunPython(seed_used_cars, unseed_used_cars),
    ]
