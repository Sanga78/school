import re

from django.core.exceptions import ValidationError


def validate_admission_number(value):
    if not value or not re.fullmatch(r'(?:[0-9]+|[0-9]{4}[A-Z][0-9]{5})', value):
        raise ValidationError(
            'Enter a numeric admission number or a legacy number in the format 1234A56789.'
        )


def validate_kenyan_birth_certificate(value):
    if value in (None, ''):
        return
    if not re.fullmatch(r'[0-9]{5}-[0-9]{5}-[0-9]{5}', value):
        raise ValidationError(
            'Enter a birth certificate number in the format 12345-12345-12345.'
        )