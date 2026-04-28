# File: /hospital-saas/hospital-saas/patient-service/apps/patients/validators.py

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as


def validate_uuid(value):
    if not isinstance(value, str) or len(value) != 36:
        raise ValidationError(
            _('Invalid UUID format.'),
            params={'value': value},
        )


def validate_tenant_id(value):
    if not isinstance(value, str) or len(value) != 36:
        raise ValidationError(
            _('Invalid tenant ID format.'),
            params={'value': value},
        )