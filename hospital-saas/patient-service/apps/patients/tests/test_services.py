from django.test import TestCase
from patients.models import Patient
from patients.services import PatientService
from uuid import uuid4

class PatientServiceTest(TestCase):
    def setUp(self):
        self.tenant_id = uuid4()
        self.patient_data = {
            'tenant_id': self.tenant_id,
            'name': 'John Doe',
            'age': 30,
            'gender': 'Male',
            'medical_history': 'No known allergies'
        }
        self.patient_service = PatientService()

    def test_create_patient(self):
        patient = self.patient_service.create_patient(self.patient_data)
        self.assertIsNotNone(patient.id)
        self.assertEqual(patient.name, self.patient_data['name'])
        self.assertEqual(patient.tenant_id, self.tenant_id)

    def test_get_patient(self):
        patient = self.patient_service.create_patient(self.patient_data)
        retrieved_patient = self.patient_service.get_patient(patient.id)
        self.assertEqual(retrieved_patient.id, patient.id)

    def test_update_patient(self):
        patient = self.patient_service.create_patient(self.patient_data)
        updated_data = {'name': 'Jane Doe'}
        updated_patient = self.patient_service.update_patient(patient.id, updated_data)
        self.assertEqual(updated_patient.name, updated_data['name'])

    def test_delete_patient(self):
        patient = self.patient_service.create_patient(self.patient_data)
        self.patient_service.delete_patient(patient.id)
        with self.assertRaises(Patient.DoesNotExist):
            self.patient_service.get_patient(patient.id)