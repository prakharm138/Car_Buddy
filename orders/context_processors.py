from .models import Notification


def unread_notifications(request):
    if not request.user.is_authenticated:
        return {"unread_notifications_count": 0}
    return {"unread_notifications_count": Notification.objects.filter(user=request.user, read=False).count()}
