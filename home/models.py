from xmlrpc.client import Boolean

from django.db import models

# Create your models here.
class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ("welcome", "Welcome"),
        ("user_logged_in", "User Logged In"),
        ("password_changed", "Password Changed"),
        ("user_logged_out", "User Logged Out"),
        ("subscription_created", "Subscription Created"),
        ("subscription_upgraded", "Subscription Upgraded"),
        ("subscription_downgraded", "Subscription Downgraded"),
        ("subscription_cancelled", "Subscription Cancelled"),
        ("subscription_renewed", "Subscription Renewed"),
        ("subscription_paused", "Subscription Paused"),
        ("subscription_resumed", "Subscription Resumed"),
        ("subscription_expired", "Subscription Expired"),
        ("subscription_expiring", "Subscription Expiring"),
        ("payment_success", "Payment Success"),
        ("payment_failed", "Payment Failed"),
        ("payment_refunded", "Payment Refunded"),
        ("payment_initiated", "Payment Initiated"),
        ("invoice_generated", "Invoice Generated"),
        ("device_registered", "Device Registered"),
        ("device_deauthorized", "Device Deauthorized"),

        ("activation_confirmed", "Activation Confirmed"),
        ("activation_code_generated", "Activation Code Generated"),
        ("activation_fraud_alert", "Activation Fraud Alert"),

        ("RESELLER_REGISTERED", "Reseller Registered"),
        ("RESELLER_APPROVED", "Reseller Approved"),
        ("RESELLER_CREDIT_LOW", "Reseller Credit Low"),
        ("RESELLER_SUB_CREATED", "Reseller Subscription Created"),

        ("HARDWARE_ORDER_CREATED", "Hardware Order Created"),
        ("HARDWARE_ORDER_SHIPPED", "Hardware Order Shipped"),
        ("HARDWARE_ORDER_DELIVERED", "Hardware Order Delivered"),

        ("GENERAL", "general")
    ]
    NOTIFICATION_CHANNELS = [
        ("email", "Email"),
        ("sms", "SMS"),
        ("push_notification", "Push Notification"),
        ("in_app", "In-App Notification")
    ]
    NOTIFICATION_STATUS = [
        ("pending", "Pending"),
        ("sent", "Sent"),
        ("failed", "Failed")
    ]
    customer_id = models.IntegerField(default=0)
    notification_type = models.CharField(max_length=255, choices=NOTIFICATION_TYPES)
    notification_channel = models.CharField(max_length=255, choices=NOTIFICATION_CHANNELS)
    status = models.CharField(max_length=255, choices=NOTIFICATION_STATUS, default="pending")
    name = models.CharField(max_length=255, null=True, blank=True)
    body = models.TextField(null=True, blank=True)
    is_read = models.BooleanField(default=False)
    read_at = models.DateTimeField(null=True, blank=True)
    sent_at = models.DateTimeField(null=True, blank=True)
    retry_count = models.IntegerField(default=0)
    error_message = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Notification {self.id} for Customer {self.customer_id} - Type: {self.notification_type} - Channel: {self.notification_channel} - Status: {self.status}"


class NotificationPreference(models.Model):
    customer_id = models.IntegerField(default=0)
    email_enabled = models.BooleanField(default=True)
    email_marketing = models.BooleanField(default=True)
    email_payment  = models.BooleanField(default=True)
    email_subscription = models.BooleanField(default=False)
    email_security = models.BooleanField(default=True)

    # SMS preferences
    sms_enabled = models.BooleanField(default=False)
    sms_payment = models.BooleanField(default=False)
    sms_security = models.BooleanField(default=True)

    # Push preferences
    push_enabled = models.BooleanField(default=True)
    push_marketing = models.BooleanField(default=True)
    push_payment = models.BooleanField(default=True)
    push_subscription = models.BooleanField(default=False)
    push_security  = models.BooleanField(default=True)

    def __str__(self):
        return f"Notification Preferences for Customer {self.customer_id}"
