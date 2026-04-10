from django.core.management.base import BaseCommand
from django.utils import timezone
from orders.models import Order, Notification


class Command(BaseCommand):
    help = "Create reminder notifications for upcoming pickups in next 24 hours."

    def handle(self, *args, **options):
        now = timezone.now()
        tomorrow = now + timezone.timedelta(days=1)
        upcoming_orders = Order.objects.filter(
            scheduled_date__gte=now.date(),
            scheduled_date__lte=tomorrow.date(),
            status__in=["booked", "assigned", "pickup"],
        )
        created = 0
        for order in upcoming_orders:
            exists = Notification.objects.filter(
                user=order.user,
                title__icontains=f"Order #{order.id} pickup reminder",
            ).exists()
            if exists:
                continue
            Notification.objects.create(
                user=order.user,
                title=f"Order #{order.id} pickup reminder",
                message=f"Your {order.get_order_type_display()} pickup is scheduled on {order.scheduled_date} at {order.scheduled_time}.",
            )
            created += 1
        self.stdout.write(self.style.SUCCESS(f"Created {created} reminder notifications."))
