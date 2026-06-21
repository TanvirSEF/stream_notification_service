from django.urls import path
from home.api_views import *

urlpatterns = [
    path('notification', UserNotificationAPIView.as_view(), name='api_user_notifications'),
    path('notification/read-all', UserNotificationReadAllAPIView.as_view(), name='api_user_notification_read_all'),
    path('notification/read/<id>', UserNotificationReadAPIView.as_view(), name='api_user_notification_read'),
    # 
    path('notification/unread-count', UserNotificationUnReadCountAPIView.as_view(), name='api_user_notification_unread_count'),
    # 
    path('preference', UserPreferenceAPIView.as_view(), name='api_user_preference'),
]