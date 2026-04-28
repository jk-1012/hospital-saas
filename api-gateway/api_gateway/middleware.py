from django.utils.deprecation import MiddlewareMixin
from django.http import JsonResponse
import jwt
from django.conf import settings

class JWTAuthenticationMiddleware(MiddlewareMixin):
    def process_request(self, request):
        auth_header = request.headers.get('Authorization')
        if auth_header is None:
            return JsonResponse({'error': 'Authorization header is missing'}, status=401)

        try:
            token = auth_header.split(' ')[1]
            payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=['HS256'])
            request.user = payload  # You can set the user object here based on your logic
        except (IndexError, jwt.ExpiredSignatureError, jwt.InvalidTokenError):
            return JsonResponse({'error': 'Invalid or expired token'}, status=401)

    def process_response(self, request, response):
        # Forward headers if needed
        response['X-Forwarded-For'] = request.META.get('REMOTE_ADDR')
        return response