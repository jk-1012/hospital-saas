from django.test import TestCase
from apps.patients.services import PatientService
from apps.patients.models import Patient

class PatientServiceTest(TestCase):

    def setUp(self):
        self.patient_service = PatientService()
        self.patient = Patient.objects.create(
            name="John Doe",
            age=30,
            medical_record_number="MRN123456"
        )

    def test_get_patient(self):
        patient = self.patient_service.get_patient(self.patient.id)
        self.assertEqual(patient.name, "John Doe")
        self.assertEqual(patient.age, 30)

    def test_update_patient(self):
        updated_patient = self.patient_service.update_patient(self.patient.id, {"name": "Jane Doe"})
        self.assertEqual(updated_patient.name, "Jane Doe")

    def test_delete_patient(self):
        self.patient_service.delete_patient(self.patient.id)
        with self.assertRaises(Patient.DoesNotExist):
            Patient.objects.get(id=self.patient.id)