from django.test import TestCase
from ..models import Appointment

class AppointmentModelTest(TestCase):
    def setUp(self):
        self.appointment = Appointment.objects.create(
            tenant_id="123e4567-e89b-12d3-a456-426614174000",
            patient_name="John Doe",
            doctor_name="Dr. Smith",
            appointment_date="2023-10-01T10:00:00Z"
        )

    def test_appointment_creation(self):
        self.assertEqual(self.appointment.patient_name, "John Doe")
        self.assertEqual(self.appointment.doctor_name, "Dr. Smith")

    def test_appointment_str(self):
        self.assertEqual(str(self.appointment), "John Doe - Dr. Smith on 2023-10-01T10:00:00Z")