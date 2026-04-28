from django.db import transaction
from .models import Patient

class PatientRepository:
    def get_all_patients(self):
        return Patient.objects.all()

    def get_patient_by_id(self, patient_id):
        try:
            return Patient.objects.get(id=patient_id)
        except Patient.DoesNotExist:
            return None

    @transaction.atomic
    def create_patient(self, patient_data):
        patient = Patient(**patient_data)
        patient.save()
        return patient

    @transaction.atomic
    def update_patient(self, patient_id, patient_data):
        patient = self.get_patient_by_id(patient_id)
        if patient:
            for attr, value in patient_data.items():
                setattr(patient, attr, value)
            patient.save()
            return patient
        return None

    @transaction.atomic
    def delete_patient(self, patient_id):
        patient = self.get_patient_by_id(patient_id)
        if patient:
            patient.delete()
            return True
        return False