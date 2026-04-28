from rest_framework.permissions import BasePermission

class IsTenantOwner(BasePermission):
    """
    Custom permission to only allow owners of a tenant to access the object.
    """

    def has_object_permission(self, request, view, obj):
        # Assuming the object has a tenant_id attribute
        return obj.tenant_id == request.user.tenant_id

class IsAuthenticatedAndTenantOwner(BasePermission):
    """
    Custom permission to only allow authenticated users who are owners of the tenant to access the object.
    """

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.tenant_id is not None

    def has_object_permission(self, request, view, obj):
        return obj.tenant_id == request.user.tenant_id