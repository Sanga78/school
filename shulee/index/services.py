from datetime import date

from django.contrib.auth import get_user_model
from django.db import transaction

from .models import AcademicYear, Notification, STANDARD_CLASS_NAMES, StudentClass


def admins():
    user_model = get_user_model()
    return user_model.objects.filter(user_type=1, is_active=True)


def _local_link(link):
    if link and link.startswith('/') and not link.startswith('//') and '\\' not in link:
        return link
    return ''


def notify(recipients, title, message, sender=None, priority='MEDIUM', link=''):
    recipients = list(recipients)
    if not recipients:
        return None

    notification = Notification.objects.create(
        title=title,
        message=message,
        sender=sender or recipients[0],
        priority=priority,
        link=_local_link(link),
    )
    notification.recipients.add(*recipients)
    return notification


def ensure_current_academic_year(today=None):
    today = today or date.today()
    with transaction.atomic():
        current = AcademicYear.objects.select_for_update().filter(is_current=True).first()
        if current and current.start_date <= today <= current.end_date:
            return current
        if current and today < current.start_date:
            return current

        year_number = today.year
        year_name = str(year_number)
        AcademicYear.objects.filter(is_current=True).update(is_current=False)
        academic_year, _ = AcademicYear.objects.get_or_create(
            name=year_name,
            defaults={
                'start_date': date(year_number, 1, 1),
                'end_date': date(year_number, 12, 31),
                'is_current': True,
            },
        )
        if not academic_year.is_current:
            academic_year.is_current = True
            academic_year.save(update_fields=['is_current'])

        for class_name in STANDARD_CLASS_NAMES:
            StudentClass.objects.get_or_create(
                name=class_name,
                academic_year=academic_year,
            )

        notify(
            admins(),
            f'Academic year {year_name} has started',
            f'The academic year {year_name} is now current.',
        )
        return academic_year
