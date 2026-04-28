from django.test import TestCase
from ..models import User  # Adjust the import based on your actual model

class UserModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create(
            username='testuser',
            email='testuser@example.com',
            password='password123'
        )

    def test_user_creation(self):
        self.assertEqual(self.user.username, 'testuser')
        self.assertEqual(self.user.email, 'testuser@example.com')

    def test_user_str(self):
        self.assertEqual(str(self.user), 'testuser')

    def test_user_email(self):
        self.assertTrue(self.user.email.endswith('@example.com'))

    def test_user_password(self):
        self.assertNotEqual(self.user.password, 'password123')  # Assuming password is hashed
        self.assertTrue(self.user.check_password('password123'))  # Assuming you have a check_password method