from django.test import TestCase
from appointments.models import Appointment
from appointments.services import AppointmentService
from appointments.serializers import AppointmentSerializer
import uuid

class AppointmentServiceTests(TestCase):
    def setUp(self):
        self.tenant_id = uuid.uuid4()
        self.appointment_data = {
            'tenant_id': self.tenant_id,
            'patient_id': uuid.uuid4(),
            'doctor_id': uuid.uuid4(),
            'date': '2023-10-01T10:00:00Z',
            'status': 'scheduled'
        }
        self.appointment = Appointment.objects.create(**self.appointment_data)

    def test_create_appointment(self):
        service = AppointmentService()
        appointment = service.create_appointment(self.appointment_data)
        self.assertIsNotNone(appointment.id)
        self.assertEqual(appointment.tenant_id, self.tenant_id)

    def test_get_appointment(self):
        service = AppointmentService()
        appointment = service.get_appointment(self.appointment.id)
        self.assertEqual(appointment.id, self.appointment.id)

    def test_update_appointment(self):
        service = AppointmentService()
        updated_data = {'status': 'completed'}
        appointment = service.update_appointment(self.appointment.id, updated_data)
        self.assertEqual(appointment.status, 'completed')

    def test_delete_appointment(self):
        service = AppointmentService()
        service.delete_appointment(self.appointment.id)
        with self.assertRaises(Appointment.DoesNotExist):
            Appointment.objects.get(id=self.appointment.id)

    def test_appointment_serializer(self):
        serializer = AppointmentSerializer(instance=self.appointment)
        self.assertEqual(serializer.data['status'], self.appointment.status)