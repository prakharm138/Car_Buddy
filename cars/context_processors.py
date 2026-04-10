from .models import Car


def logged_in_user_car(request):
    if not request.user.is_authenticated:
        return {"header_user_car": None}

    user_cars = Car.objects.filter(owner=request.user)
    car = user_cars.filter(model__icontains="santro").first() or user_cars.first()
    return {"header_user_car": car}
