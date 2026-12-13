from .models import Notification


def notifications(request):
    if not request.user.is_authenticated:
        return {'unread_notification_count': 0}

    unread_count = Notification.objects.filter(
        recipients=request.user,
    ).exclude(
        read_statuses__user=request.user,
    ).count()
    return {'unread_notification_count': unread_count}
