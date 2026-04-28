from django.urls import path, include

urlpatterns = [
    path('patients/', include('apps.patients.urls')),
]