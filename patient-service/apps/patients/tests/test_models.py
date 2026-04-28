from django.test import TestCase
from ..models import Patient

class PatientModelTest(TestCase):

    def setUp(self):
        self.patient = Patient.objects.create(
            first_name="John",
            last_name="Doe",
            date_of_birth="1990-01-01",
            email="john.doe@example.com",
            phone_number="1234567890"
        )

    def test_patient_creation(self):
        self.assertEqual(self.patient.first_name, "John")
        self.assertEqual(self.patient.last_name, "Doe")
        self.assertEqual(self.patient.date_of_birth.strftime("%Y-%m-%d"), "1990-01-01")
        self.assertEqual(self.patient.email, "john.doe@example.com")
        self.assertEqual(self.patient.phone_number, "1234567890")

    def test_patient_str(self):
        self.assertEqual(str(self.patient), "John Doe")