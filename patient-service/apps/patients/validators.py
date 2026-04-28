from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _

def validate_patient_age(value):
    if value < 0 or value > 120:
        raise ValidationError(
            _('Age must be between 0 and 120.'),
            params={'value': value},
        )

def validate_patient_email(value):
    if '@' not in value or '.' not in value.split('@')[-1]:
        raise ValidationError(
            _('Enter a valid email address.'),
            params={'value': value},
        )