from django.shortcuts import render, get_object_or_404
from orders.models import Order, Notification
from cars.models import Car

def service_menu(request):
    services = [
        {"name": "Book Online Service", "url": "book_online"},
        {"name": "Order Genuine Parts", "url": "order_parts"},
        {"name": "Sell Your Car", "url": "sell_car"},
        {"name": "Car Wash", "url": "car_wash"},
    ]
    return render(request, "services/service_menu.html", {"services": services})


def _selected_car_from_request(request):
    car_id = request.GET.get("car_id") or request.POST.get("car_id")
    if not car_id:
        return None
    if request.user.is_authenticated:
        return get_object_or_404(Car, id=car_id, owner=request.user)
    return get_object_or_404(Car, id=car_id)


def _render_service_confirmation(request, service_name, car_details, pickup_date, pickup_time, message):
    return render(
        request,
        "services/service_confirmation.html",
        {
            "service_name": service_name,
            "car_details": car_details,
            "pickup_date": pickup_date,
            "pickup_time": pickup_time,
            "message": message,
        },
    )


def _create_order_with_notification(request, order_type, details, pickup_date, pickup_time):
    order = Order.objects.create(
        user=request.user,
        order_type=order_type,
        details=details,
        status="booked",
        scheduled_date=pickup_date or None,
        scheduled_time=pickup_time or None,
    )
    Notification.objects.create(
        user=request.user,
        title=f"{order.get_order_type_display()} request created",
        message=f"Order #{order.id} has been booked for {pickup_date} at {pickup_time}.",
    )
    return order


def book_online(request):
    selected_car = _selected_car_from_request(request)
    if request.method == "POST":
        car_details = f"{selected_car.brand} {selected_car.model} ({selected_car.year})" if selected_car else request.POST.get("car_details")
        km_run = request.POST.get("km_run")
        contact = request.POST.get("contact")
        pickup_date = request.POST.get("pickup_date")
        pickup_time = request.POST.get("pickup_time")

        # Save to DB if you have a Booking model (optional)
        # For now, just show confirmation
        _create_order_with_notification(
            request,
            "service",
            f"{car_details}, {km_run} km, Contact: {contact}, Pickup: {pickup_date} {pickup_time}",
            pickup_date,
            pickup_time,
        )

        confirmation = (
            f"Thank you! Your service is booked. "
            f"We will contact you soon and assign a mechanic. "
            f"Your car ({car_details}, {km_run} km) will be taken for service on "
            f"{pickup_date} at {pickup_time}."
        )

        return _render_service_confirmation(
            request,
            "Online Service Booking",
            car_details,
            pickup_date,
            pickup_time,
            confirmation,
        )

    return render(request, "services/book_online.html", {"selected_car": selected_car})


def order_parts(request):
    selected_car = _selected_car_from_request(request)
    if request.method == "POST":
        car_details = f"{selected_car.brand} {selected_car.model} ({selected_car.year})" if selected_car else request.POST.get("car_details")
        part_name = request.POST.get("part_name")
        quantity = request.POST.get("quantity")
        contact = request.POST.get("contact")
        pickup_date = request.POST.get("pickup_date")
        pickup_time = request.POST.get("pickup_time")

        # Save order to database
        _create_order_with_notification(
            request,
            "parts",
            f"{quantity} x {part_name} for {car_details} (Contact: {contact}), Pickup: {pickup_date} {pickup_time}",
            pickup_date,
            pickup_time,
        )

        confirmation = (
            f"Thank you! Your order for {quantity} x {part_name} "
            f"for {car_details} has been placed. "
            f"We will contact you soon at {contact} to confirm delivery and pickup slot."
        )

        return _render_service_confirmation(
            request,
            "Genuine Parts Order",
            car_details,
            pickup_date,
            pickup_time,
            confirmation,
        )

    return render(request, "services/order_parts.html", {"selected_car": selected_car})



def sell_car(request):
    selected_car = _selected_car_from_request(request)
    if request.method == "POST":
        car_details = f"{selected_car.brand} {selected_car.model} ({selected_car.year})" if selected_car else request.POST.get("car_details")
        km_run = request.POST.get("km_run")
        contact = request.POST.get("contact")
        address = request.POST.get("address")
        pickup_date = request.POST.get("pickup_date")
        pickup_time = request.POST.get("pickup_time")
        
        _create_order_with_notification(
            request,
            "sell",
            f"{car_details}, {km_run} km, Contact: {contact}, Address: {address}, Pickup: {pickup_date} {pickup_time}",
            pickup_date,
            pickup_time,
        )


        confirmation = (
            f"Thank you! Your request to sell your car ({car_details}, {km_run} km) "
            f"has been submitted. We will contact you soon at {contact} and assign a mechanic "
            f"to visit {address} on {pickup_date} at {pickup_time} for inspection and accurate valuation."
        )

        return _render_service_confirmation(
            request,
            "Sell Car Request",
            car_details,
            pickup_date,
            pickup_time,
            confirmation,
        )

    return render(request, "services/sell_car.html", {"selected_car": selected_car})


def car_wash(request):
    selected_car = _selected_car_from_request(request)
    if request.method == "POST":
        car_details = f"{selected_car.brand} {selected_car.model} ({selected_car.year})" if selected_car else request.POST.get("car_details")
        address = request.POST.get("address")
        wash_type = request.POST.get("wash_type")
        pickup_date = request.POST.get("pickup_date")
        pickup_time = request.POST.get("pickup_time")

        _create_order_with_notification(
            request,
            "wash",
            f"{wash_type} for {car_details}, Address: {address}, Pickup: {pickup_date} {pickup_time}",
            pickup_date,
            pickup_time,
        )


        confirmation = (
            f"Thank you! Your {wash_type} for {car_details} has been booked. "
            f"We will send a team to {address} on {pickup_date} at {pickup_time}. "
            f"Our mechanic will ensure your car is washed and serviced properly."
        )

        return _render_service_confirmation(
            request,
            "Car Wash Booking",
            car_details,
            pickup_date,
            pickup_time,
            confirmation,
        )

    return render(request, "services/car_wash.html", {"selected_car": selected_car})
