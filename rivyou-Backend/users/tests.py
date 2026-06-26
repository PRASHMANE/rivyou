from django.test import TestCase

# Create your tests here.
from django.contrib.auth.models import User

from rest_framework.test import APITestCase

class AuthTests(APITestCase):

    def test_register_user(self):

        response = self.client.post(
            "/api/auth/register/",
            {
                "username": "prash",
                "email": "prash@gmail.com",
                "password": "StrongPassword123!"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            201
        )