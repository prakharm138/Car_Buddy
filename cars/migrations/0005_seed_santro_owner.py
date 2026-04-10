from django.db import migrations


def seed_santro_owner(apps, schema_editor):
    User = apps.get_model("users", "User")
    Car = apps.get_model("cars", "Car")

    user, _ = User.objects.get_or_create(
        username="santro_owner",
        defaults={
            "email": "santro.owner@example.com",
            "role": "customer",
        },
    )

    Car.objects.get_or_create(
        owner=user,
        brand="Hyundai",
        model="Santro",
        year=2019,
        defaults={"price": "395000.00", "resale_value": "365000.00"},
    )


def unseed_santro_owner(apps, schema_editor):
    User = apps.get_model("users", "User")
    Car = apps.get_model("cars", "Car")

    Car.objects.filter(brand="Hyundai", model="Santro", year=2019).delete()
    User.objects.filter(username="santro_owner").delete()


class Migration(migrations.Migration):
    dependencies = [
        ("cars", "0004_seed_used_cars"),
        ("users", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_santro_owner, unseed_santro_owner),
    ]
