from django.urls import path, include

urlpatterns = [
    path('api/', include('apps.gateway.urls')),
    path('auth/', include('apps.auth.urls')),
]