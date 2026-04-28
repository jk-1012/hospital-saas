from uuid import uuid4
from django.db import models
from django.conf import settings

class Patient(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    tenant_id = models.UUIDField()
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    date_of_birth = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('tenant_id', 'id')

class PatientService:
    @staticmethod
    def create_patient(tenant_id, first_name, last_name, date_of_birth):
        patient = Patient.objects.create(
            tenant_id=tenant_id,
            first_name=first_name,
            last_name=last_name,
            date_of_birth=date_of_birth
        )
        return patient

    @staticmethod
    def get_patient(patient_id, tenant_id):
        return Patient.objects.get(id=patient_id, tenant_id=tenant_id)

    @staticmethod
    def update_patient(patient_id, tenant_id, **kwargs):
        patient = PatientService.get_patient(patient_id, tenant_id)
        for attr, value in kwargs.items():
            setattr(patient, attr, value)
        patient.save()
        return patient

    @staticmethod
    def delete_patient(patient_id, tenant_id):
        patient = PatientService.get_patient(patient_id, tenant_id)
        patient.delete()
        return True

    @staticmethod
    def list_patients(tenant_id):
        return Patient.objects.filter(tenant_id=tenant_id)