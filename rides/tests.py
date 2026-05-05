from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status

# Create your tests here.
class DriverAPITest(APITestCase):

    def test_create_driver(self):
        url = reverse('driver-list')  # your URL name

        payload = {
            "name": "Ramesh Shukla",
            "license_number": "LIC345",
            "phone_number": "9876543233"
        }

        response = self.client.post(url, payload, format='json')

        assert response.status_code == status.HTTP_201_CREATED
        assert response.data["name"] == "Ramesh Shukla"