from rest_framework import serializers


class UserNotificationReadSerializer(serializers.Serializer):
    is_read = serializers.BooleanField()



class UserPreferenceSerializer(serializers.Serializer):
    email_enabled = serializers.BooleanField()
    email_marketing = serializers.BooleanField()
    email_payment = serializers.BooleanField()
    email_subscription = serializers.BooleanField()
    email_security = serializers.BooleanField()
    sms_enabled = serializers.BooleanField()
    sms_payment = serializers.BooleanField()
    sms_security = serializers.BooleanField()
    push_enabled = serializers.BooleanField()
    push_marketing = serializers.BooleanField()
    push_payment = serializers.BooleanField()
    push_subscription = serializers.BooleanField()
    push_security = serializers.BooleanField()
