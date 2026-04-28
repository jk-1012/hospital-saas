from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

class GatewayViewTests(APITestCase):
    def setUp(self):
        # Create a user and obtain a JWT token for authentication
        self.user = self.create_user()
        self.token = RefreshToken.for_user(self.user)

    def create_user(self):
        from django.contrib.auth import get_user_model
        User = get_user_model()
        return User.objects.create_user(username='testuser', password='testpassword')

    def test_example_view(self):
        url = reverse('example-view')  # Replace with your actual view name
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + str(self.token))
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Add more assertions based on your view's expected behavior

    def test_invalid_jwt(self):
        url = reverse('example-view')  # Replace with your actual view name
        self.client.credentials(HTTP_AUTHORIZATION='Bearer invalidtoken')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_no_authentication(self):
        url = reverse('example-view')  # Replace with your actual view name
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)