from django.urls import path
from .views import UserCreateView, UserLoginView, UserDetailView

urlpatterns = [
    path('register/', UserCreateView.as_view(), name='user-register'),
    path('login/', UserLoginView.as_view(), name='user-login'),
    path('user/<uuid:pk>/', UserDetailView.as_view(), name='user-detail'),
]