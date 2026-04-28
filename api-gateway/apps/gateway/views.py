from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.http import JsonResponse

class GatewayView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        # Example of forwarding headers and processing requests
        headers = {key: value for key, value in request.headers.items()}
        # Here you would implement the logic to route requests to the appropriate service
        return Response({"message": "GET request processed", "headers": headers})

    def post(self, request, *args, **kwargs):
        # Example of processing a POST request
        data = request.data
        # Here you would implement the logic to route requests to the appropriate service
        return Response({"message": "POST request processed", "data": data})