from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'date_of_birth', 'gender', 'created_at')
    search_fields = ('name', 'id')
    list_filter = ('gender', 'created_at')
    ordering = ('created_at',)