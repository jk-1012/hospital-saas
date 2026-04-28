from apps.patients.models import Patient
from apps.patients.serializers import PatientSerializer

class PatientUseCase:
    def __init__(self):
        pass

    def create_patient(self, data):
        serializer = PatientSerializer(data=data)
        if serializer.is_valid():
            patient = serializer.save()
            return patient
        return None

    def get_patient(self, patient_id):
        try:
            patient = Patient.objects.get(id=patient_id)
            return patient
        except Patient.DoesNotExist:
            return None

    def update_patient(self, patient_id, data):
        try:
            patient = Patient.objects.get(id=patient_id)
            serializer = PatientSerializer(patient, data=data, partial=True)
            if serializer.is_valid():
                updated_patient = serializer.save()
                return updated_patient
            return None
        except Patient.DoesNotExist:
            return None

    def delete_patient(self, patient_id):
        try:
            patient = Patient.objects.get(id=patient_id)
            patient.delete()
            return True
        except Patient.DoesNotExist:
            return False

    def list_patients(self):
        return Patient.objects.all()