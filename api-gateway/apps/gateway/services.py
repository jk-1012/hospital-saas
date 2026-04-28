from django.conf import settings
import requests
from rest_framework.exceptions import AuthenticationFailed

class GatewayService:
    def __init__(self):
        self.auth_service_url = settings.AUTH_SERVICE_URL
        self.service_urls = settings.SERVICE_URLS

    def validate_jwt(self, token):
        response = requests.get(f"{self.auth_service_url}/validate/", headers={"Authorization": f"Bearer {token}"})
        if response.status_code != 200:
            raise AuthenticationFailed("Invalid token")
        return response.json()

    def forward_request(self, service_name, endpoint, data=None, headers=None):
        service_url = self.service_urls.get(service_name)
        if not service_url:
            raise ValueError("Service not found")

        url = f"{service_url}/{endpoint}"
        response = requests.post(url, json=data, headers=headers)
        return response.json(), response.status_code

    def get_service_data(self, service_name, endpoint, headers=None):
        service_url = self.service_urls.get(service_name)
        if not service_url:
            raise ValueError("Service not found")

        url = f"{service_url}/{endpoint}"
        response = requests.get(url, headers=headers)
        return response.json(), response.status_code

    def handle_request(self, service_name, endpoint, method='GET', data=None, headers=None):
        if method == 'POST':
            return self.forward_request(service_name, endpoint, data, headers)
        elif method == 'GET':
            return self.get_service_data(service_name, endpoint, headers)
        else:
            raise ValueError("Unsupported HTTP method")