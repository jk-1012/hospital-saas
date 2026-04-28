from django.test import TestCase
from ..models import Patient

class PatientModelTest(TestCase):
    def setUp(self):
        self.patient = Patient.objects.create(
            tenant_id='123e4567-e89b-12d3-a456-426614174000',
            first_name='John',
            last_name='Doe',
            date_of_birth='1990-01-01'
        )

    def test_patient_creation(self):
        self.assertEqual(self.patient.first_name, 'John')
        self.assertEqual(self.patient.last_name, 'Doe')
        self.assertEqual(str(self.patient.tenant_id), '123e4567-e89b-12d3-a456-426614174000')

    def test_patient_str(self):
        self.assertEqual(str(self.patient), 'John Doe')  # Assuming __str__ method is defined in the model

    def test_patient_age(self):
        self.assertEqual(self.patient.get_age(), 33)  # Assuming get_age method is defined in the model

    def test_patient_tenant_id(self):
        self.assertIsNotNone(self.patient.tenant_id)