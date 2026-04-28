from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'tenant_id', 'created_at', 'updated_at')
    search_fields = ('name',)
    list_filter = ('tenant_id', 'created_at')
    ordering = ('created_at',)