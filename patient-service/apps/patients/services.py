from .models import Patient
from .repositories import PatientRepository

class PatientService:
    def __init__(self):
        self.repository = PatientRepository()

    def create_patient(self, data):
        patient = Patient(**data)
        return self.repository.save(patient)

    def get_patient(self, patient_id):
        return self.repository.get(patient_id)

    def update_patient(self, patient_id, data):
        patient = self.repository.get(patient_id)
        for key, value in data.items():
            setattr(patient, key, value)
        return self.repository.save(patient)

    def delete_patient(self, patient_id):
        patient = self.repository.get(patient_id)
        return self.repository.delete(patient)