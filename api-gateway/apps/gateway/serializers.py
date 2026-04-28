from rest_framework import serializers

class GatewayRequestSerializer(serializers.Serializer):
    method = serializers.CharField(max_length=10)
    path = serializers.CharField(max_length=255)
    headers = serializers.DictField(child=serializers.CharField())
    body = serializers.JSONField(required=False)

class GatewayResponseSerializer(serializers.Serializer):
    status_code = serializers.IntegerField()
    headers = serializers.DictField(child=serializers.CharField())
    body = serializers.JSONField()