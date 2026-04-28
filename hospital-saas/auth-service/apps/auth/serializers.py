from rest_framework import serializers
from .models import User  # Assuming User is the model you want to serialize

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'tenant_id', 'username', 'email', 'first_name', 'last_name', 'is_active', 'is_staff']
        read_only_fields = ['id', 'tenant_id']  # Assuming these fields should not be writable

class UserCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['tenant_id', 'username', 'email', 'password', 'first_name', 'last_name']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        user = User(**validated_data)
        user.set_password(validated_data['password'])
        user.save()
        return user

class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'is_active', 'is_staff']