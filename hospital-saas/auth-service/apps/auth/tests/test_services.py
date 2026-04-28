from django.test import TestCase
from apps.auth.services import AuthService
from apps.auth.models import User

class AuthServiceTest(TestCase):
    def setUp(self):
        self.user_data = {
            'username': 'testuser',
            'password': 'testpassword',
            'email': 'testuser@example.com'
        }
        self.auth_service = AuthService()

    def test_create_user(self):
        user = self.auth_service.create_user(**self.user_data)
        self.assertIsNotNone(user)
        self.assertEqual(user.username, self.user_data['username'])

    def test_authenticate_user(self):
        self.auth_service.create_user(**self.user_data)
        user = self.auth_service.authenticate_user(self.user_data['username'], self.user_data['password'])
        self.assertIsNotNone(user)
        self.assertEqual(user.username, self.user_data['username'])

    def test_authenticate_user_invalid_password(self):
        self.auth_service.create_user(**self.user_data)
        user = self.auth_service.authenticate_user(self.user_data['username'], 'wrongpassword')
        self.assertIsNone(user)

    def test_authenticate_user_non_existent(self):
        user = self.auth_service.authenticate_user('nonexistent', 'password')
        self.assertIsNone(user)