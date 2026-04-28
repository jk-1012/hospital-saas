from rest_framework.permissions import BasePermission

class IsOwner(BasePermission):
    """
    Custom permission to only allow owners of an object to edit it.
    """

    def has_object_permission(self, request, view, obj):
        # Check if the user is the owner of the object
        return obj.owner == request.user

class IsAdminUser(BasePermission):
    """
    Custom permission to only allow admin users to access certain views.
    """

    def has_permission(self, request, view):
        return request.user and request.user.is_staff

class IsTenantUser(BasePermission):
    """
    Custom permission to ensure that users can only access resources
    that belong to their tenant.
    """

    def has_object_permission(self, request, view, obj):
        # Assuming the object has a tenant_id attribute
        return obj.tenant_id == request.user.tenant_id

    def has_permission(self, request, view):
        # Additional checks can be added here if needed
        return request.user.is_authenticated