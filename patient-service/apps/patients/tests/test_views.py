from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Patient

class PatientViewSetTests(APITestCase):
    def setUp(self):
        self.patient_data = {
            'name': 'John Doe',
            'age': 30,
            'gender': 'Male',
            'medical_history': 'No known allergies',
        }
        self.patient = Patient.objects.create(**self.patient_data)

    def test_create_patient(self):
        response = self.client.post(reverse('patient-list'), self.patient_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Patient.objects.count(), 2)

    def test_get_patient(self):
        response = self.client.get(reverse('patient-detail', args=[self.patient.id]), format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], self.patient_data['name'])

    def test_update_patient(self):
        updated_data = {'name': 'Jane Doe'}
        response = self.client.patch(reverse('patient-detail', args=[self.patient.id]), updated_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.patient.refresh_from_db()
        self.assertEqual(self.patient.name, updated_data['name'])

    def test_delete_patient(self):
        response = self.client.delete(reverse('patient-detail', args=[self.patient.id]), format='json')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Patient.objects.count(), 0)