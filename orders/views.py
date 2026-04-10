from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import Order, Notification, OrderStatusHistory


@login_required
def notifications_list(request):
    notifications = Notification.objects.filter(user=request.user)
    return render(request, "orders/notifications.html", {"notifications": notifications})


@login_required
def mark_notification_read(request, notification_id):
    notification = get_object_or_404(Notification, id=notification_id, user=request.user)
    notification.read = True
    notification.save(update_fields=["read"])
    return redirect("notifications_list")


@login_required
def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    # Mechanics/admin can update all; customers only their own.
    if request.user.role == "customer" and order.user_id != request.user.id:
        return redirect("order_summary")

    if request.method == "POST":
        new_status = request.POST.get("status")
        note = request.POST.get("note", "")
        valid_statuses = {choice[0] for choice in Order.STATUS_CHOICES}
        if new_status in valid_statuses and new_status != order.status:
            old_status = order.status
            order.status = new_status
            order.save(update_fields=["status", "updated_at"])
            OrderStatusHistory.objects.create(
                order=order, old_status=old_status, new_status=new_status, note=note
            )
            Notification.objects.create(
                user=order.user,
                title=f"Order #{order.id} status updated",
                message=f"Status changed from {old_status} to {new_status}.",
            )
    return redirect("order_summary")

@login_required
def order_summary(request):
    if request.user.role in ["admin", "mechanic"]:
        order_qs = Order.objects.select_related("user").all()
    else:
        order_qs = Order.objects.select_related("user").filter(user=request.user)
    total_orders = order_qs.count()
    parts_orders = order_qs.filter(order_type="parts").count()
    wash_orders = order_qs.filter(order_type="wash").count()
    service_orders = order_qs.filter(order_type="service").count()
    sell_orders = order_qs.filter(order_type="sell").count()

    context = {
        "total_orders": total_orders,
        "parts_orders": parts_orders,
        "wash_orders": wash_orders,
        "service_orders": service_orders,
        "sell_orders": sell_orders,
        "orders": order_qs.order_by("-created_at")[:20],
        "status_choices": Order.STATUS_CHOICES,
    }
    return render(request, "orders/order_summary.html", context)