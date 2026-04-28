from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Patient
from .serializers import PatientSerializer

class PatientViewSetTests(APITestCase):
    def setUp(self):
        self.patient_data = {
            "tenant_id": "some-tenant-id",
            "name": "John Doe",
            "age": 30,
            "gender": "Male",
            "medical_history": "None"
        }
        self.patient = Patient.objects.create(**self.patient_data)

    def test_create_patient(self):
        response = self.client.post(reverse('patient-list'), self.patient_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Patient.objects.count(), 2)

    def test_get_patient(self):
        response = self.client.get(reverse('patient-detail', kwargs={'pk': self.patient.id}))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], self.patient.name)

    def test_update_patient(self):
        updated_data = {
            "name": "Jane Doe",
            "age": 28,
            "gender": "Female",
            "medical_history": "Allergy"
        }
        response = self.client.put(reverse('patient-detail', kwargs={'pk': self.patient.id}), updated_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.patient.refresh_from_db()
        self.assertEqual(self.patient.name, updated_data['name'])

    def test_delete_patient(self):
        response = self.client.delete(reverse('patient-detail', kwargs={'pk': self.patient.id}))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Patient.objects.count(), 0)