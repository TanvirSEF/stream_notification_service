from rest_framework import serializers

class AdminNotificationSerializer(serializers.Serializer):
    user_id = serializers.IntegerField()
    notification_type = serializers.CharField(max_length=100)
    notification_channel = serializers.CharField(max_length=100)
    name = serializers.CharField(max_length=200)
    body = serializers.CharField()
