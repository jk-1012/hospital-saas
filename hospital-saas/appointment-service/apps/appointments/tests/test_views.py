from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Appointment
from .serializers import AppointmentSerializer

class AppointmentViewSetTests(APITestCase):
    def setUp(self):
        self.appointment = Appointment.objects.create(
            tenant_id='test-tenant-id',
            patient_name='John Doe',
            appointment_time='2023-10-01T10:00:00Z',
            reason='Checkup'
        )
        self.url = reverse('appointment-detail', kwargs={'pk': self.appointment.pk})

    def test_get_appointment(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, AppointmentSerializer(self.appointment).data)

    def test_create_appointment(self):
        data = {
            'tenant_id': 'test-tenant-id',
            'patient_name': 'Jane Doe',
            'appointment_time': '2023-10-02T10:00:00Z',
            'reason': 'Consultation'
        }
        response = self.client.post(reverse('appointment-list'), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Appointment.objects.count(), 2)

    def test_update_appointment(self):
        data = {
            'tenant_id': 'test-tenant-id',
            'patient_name': 'John Smith',
            'appointment_time': '2023-10-01T11:00:00Z',
            'reason': 'Follow-up'
        }
        response = self.client.put(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.appointment.refresh_from_db()
        self.assertEqual(self.appointment.patient_name, 'John Smith')

    def test_delete_appointment(self):
        response = self.client.delete(self.url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Appointment.objects.count(), 0)