from django.utils import timezone

from .services import ensure_current_academic_year


class AcademicYearRolloverMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        ensure_current_academic_year(timezone.localdate())
        return self.get_response(request)
