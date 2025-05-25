from django.test import TestCase
from django.urls import reverse


class RegisterUserTestCase(TestCase):
    def test_user_registration(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)

