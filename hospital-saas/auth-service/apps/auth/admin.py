from django.contrib import admin
from .models import User, Role

class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'role', 'tenant_id', 'date_joined')
    search_fields = ('username', 'email')
    list_filter = ('role',)

class RoleAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'tenant_id')
    search_fields = ('name',)

admin.site.register(User, UserAdmin)
admin.site.register(Role, RoleAdmin)