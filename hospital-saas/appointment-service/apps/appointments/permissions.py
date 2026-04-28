# The contents of the file: /hospital-saas/hospital-saas/appointment-service/apps/appointments/permissions.py

from rest_framework.permissions import BasePermission

class IsOwner(BasePermission):
    """
    Custom permission to only allow owners of an appointment to edit it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user

class IsTenantOwner(BasePermission):
    """
    Custom permission to only allow access to tenants' appointments.
    """

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.tenant_id == view.kwargs['tenant_id']