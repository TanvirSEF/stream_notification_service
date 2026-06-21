from django.urls import path
from superadmin.api_views import *

urlpatterns = [
    path('notification', AdminNotificationAPIView.as_view(), name='api_admin_notifications'),
    path('notification/<id>', AdminNotificationSingleAPIView.as_view(), name='api_admin_notification_single'),
]