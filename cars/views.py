from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Car, UsedCar, TestDriveBooking
from orders.models import Order

def car_list(request):
    cars = Car.objects.select_related("owner").all()
    return render(request, "cars/car_list.html", {"cars": cars})

def profile(request):
    return render(request, "profile.html")

@login_required
def add_car(request):
    if request.method == "POST":
        brand = request.POST.get("brand")
        model = request.POST.get("model")
        year = request.POST.get("year")
        price = request.POST.get("price")

        if brand and model and year and price:
            Car.objects.create(
                owner=request.user,
                brand=brand,
                model=model,
                year=year,
                price=price
            )
            return redirect("car_list")
    return render(request, "cars/add_car.html")


@login_required
def car_actions(request, car_id):
    if request.user.is_authenticated:
        car = get_object_or_404(Car, id=car_id, owner=request.user)
    else:
        car = get_object_or_404(Car, id=car_id)
    return render(request, "cars/car_actions.html", {"car": car})


def used_car_list(request):
    used_cars = UsedCar.objects.filter(is_available=True)

    city = request.GET.get("city", "").strip()
    fuel = request.GET.get("fuel", "").strip()
    transmission = request.GET.get("transmission", "").strip()
    min_price = request.GET.get("min_price", "").strip()
    max_price = request.GET.get("max_price", "").strip()
    min_year = request.GET.get("min_year", "").strip()
    max_year = request.GET.get("max_year", "").strip()
    search = request.GET.get("search", "").strip()
    sort = request.GET.get("sort", "price_asc")

    if city:
        used_cars = used_cars.filter(city__icontains=city)
    if fuel:
        used_cars = used_cars.filter(fuel_type__iexact=fuel)
    if transmission:
        used_cars = used_cars.filter(transmission__iexact=transmission)
    if min_price:
        used_cars = used_cars.filter(price__gte=min_price)
    if max_price:
        used_cars = used_cars.filter(price__lte=max_price)
    if min_year:
        used_cars = used_cars.filter(year__gte=min_year)
    if max_year:
        used_cars = used_cars.filter(year__lte=max_year)
    if search:
        used_cars = used_cars.filter(Q(brand__icontains=search) | Q(model__icontains=search))

    order_map = {
        "price_asc": "price",
        "price_desc": "-price",
        "year_desc": "-year",
        "year_asc": "year",
        "km_asc": "kilometers",
        "km_desc": "-kilometers",
    }
    used_cars = used_cars.order_by(order_map.get(sort, "price"))

    paginator = Paginator(used_cars, 6)
    page_obj = paginator.get_page(request.GET.get("page"))

    cars_with_signals = []
    for car in page_obj:
        fair_min = int(float(car.price) * 0.92)
        fair_max = int(float(car.price) * 1.08)
        deal_label = "fair"
        if car.kilometers < 30000 and car.year >= 2021:
            deal_label = "good_deal"
        elif car.kilometers > 80000:
            deal_label = "high"
        trust_score = 70
        if car.kilometers < 50000:
            trust_score += 12
        if car.year >= 2020:
            trust_score += 10
        if car.transmission.lower() == "automatic":
            trust_score += 3
        trust_score = min(95, trust_score)
        cars_with_signals.append(
            {
                "car": car,
                "fair_min": fair_min,
                "fair_max": fair_max,
                "deal_label": deal_label,
                "trust_score": trust_score,
            }
        )

    return render(
        request,
        "cars/used_car_list.html",
        {
            "cars_with_signals": cars_with_signals,
            "page_obj": page_obj,
            "active_filters": {
                "city": city,
                "fuel": fuel,
                "transmission": transmission,
                "min_price": min_price,
                "max_price": max_price,
                "min_year": min_year,
                "max_year": max_year,
                "search": search,
                "sort": sort,
            },
        },
    )


@login_required
def book_test_drive(request, used_car_id):
    used_car = get_object_or_404(UsedCar, id=used_car_id, is_available=True)

    if request.method == "POST":
        full_name = request.POST.get("full_name")
        contact_number = request.POST.get("contact_number")
        preferred_date = request.POST.get("preferred_date")
        preferred_time = request.POST.get("preferred_time")

        TestDriveBooking.objects.create(
            used_car=used_car,
            user=request.user,
            full_name=full_name,
            contact_number=contact_number,
            preferred_date=preferred_date,
            preferred_time=preferred_time,
        )

        confirmation = (
            f"Test drive confirmed for {used_car.brand} {used_car.model}. "
            f"Our advisor will contact you at {contact_number} before your slot."
        )
        return render(
            request,
            "cars/book_test_drive.html",
            {"used_car": used_car, "confirmation": confirmation},
        )

    return render(request, "cars/book_test_drive.html", {"used_car": used_car})


@login_required
def my_garage(request):
    user_cars = Car.objects.filter(owner=request.user).order_by("-id")
    active_orders = Order.objects.filter(
        user=request.user,
        status__in=["booked", "assigned", "pickup", "in_service"],
    ).order_by("-created_at")
    recent_test_drives = TestDriveBooking.objects.filter(user=request.user).select_related("used_car").order_by("-created_at")[:5]

    stats = {
        "total_cars": user_cars.count(),
        "active_orders": active_orders.count(),
        "completed_orders": Order.objects.filter(user=request.user, status="completed").count(),
        "test_drives": TestDriveBooking.objects.filter(user=request.user).count(),
    }
    return render(
        request,
        "cars/my_garage.html",
        {
            "user_cars": user_cars,
            "active_orders": active_orders[:8],
            "recent_test_drives": recent_test_drives,
            "stats": stats,
        },
    )