import requests
from datetime import datetime
from django.shortcuts import render, get_object_or_404
from home.models import *
from home.serializers import *
from django.db import transaction
from django.db.models import Q
from decouple import config
# 
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from home.permissions import IsAdminUserRole, IsCustomerRole
from drf_yasg.utils import swagger_auto_schema
from rest_framework.parsers import JSONParser



class UserNotificationAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Retrieve the Notification information of the authenticated user.",
        responses={200: "Notification information retrieved successfully."}
    )
    def get(self, request):
        try:
            user = request.user
            content = Notification.objects.filter(customer_id=user.id)
            data = [
                {
                    "id": ch.id,
                    "notification_type": ch.notification_type,
                    "notification_channel": ch.notification_channel,
                    "name": ch.name,
                    "body": ch.body,
                    "is_read": ch.is_read,
                    "created_at": ch.created_at,
                    "updated_at": ch.updated_at,
                } for ch in content
            ]
            return Response(data, status=status.HTTP_200_OK)
        except Notification.DoesNotExist:
            return Response({"error": "No Notification found."}, status=status.HTTP_404_NOT_FOUND)

    @swagger_auto_schema(
        operation_description="Delete all notification",
        responses={204: "Deleted all successfully"}
    )
    def delete(self, request):
        nts = Notification.objects.filter(customer_id=request.user.id)
        nts.delete()
        return Response({'message': 'Notification deleted successfully'}, status=status.HTTP_204_NO_CONTENT)
        


class UserNotificationUnReadCountAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Retrieve the Notification information of the authenticated user.",
        responses={200: "Notification information retrieved successfully."}
    )
    def get(self, request):
        try:
            user = request.user
            content = Notification.objects.filter(customer_id=user.id, is_read=False).count()
            data = {
                "unread_count": content
            }
            return Response(data, status=status.HTTP_200_OK)
        except Notification.DoesNotExist:
            return Response({"error": "No Notification found."}, status=status.HTTP_404_NOT_FOUND)



class UserNotificationReadAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Notification Read Status Update",
        request_body=UserNotificationReadSerializer,
        responses={200: "Notification Read Status Updated Successfully", 400: "Validation Error"}
    )
    def put(self, request, id):
        try:
            data = JSONParser().parse(request)
            serializer = UserNotificationReadSerializer(data=data)
            mv = Notification.objects.get(id=id, customer_id=request.user.id)
            if not serializer.is_valid():
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            
            with transaction.atomic():
                v_data = serializer.validated_data
                
                mv.is_read = v_data.get('is_read')
                mv.save()
                return Response({'message': 'Notification Read Status Updated Successfully'}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    @swagger_auto_schema(
        operation_description="Delete notification",
        responses={204: "Deleted successfully"}
    )
    def delete(self, request, id):
        notification_obj = get_object_or_404(Notification, id=id, customer_id=request.user.id)
        notification_obj.delete()
        return Response({'message': 'Notification deleted successfully'}, status=status.HTTP_204_NO_CONTENT)



class UserNotificationReadAllAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Notification Read Status Update",
        request_body=UserNotificationReadSerializer,
        responses={200: "Notification Read Status Updated Successfully", 400: "Validation Error"}
    )
    def put(self, request):
        try:
            data = JSONParser().parse(request)
            serializer = UserNotificationReadSerializer(data=data)
            mv = Notification.objects.filter(customer_id=request.user.id, is_read=False)
            if not serializer.is_valid():
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            
            with transaction.atomic():
                for notification in mv:
                    notification.is_read = serializer.validated_data.get('is_read')
                    notification.save()
                return Response({'message': 'Notification Read Status Updated Successfully'}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



class UserPreferenceAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Retrieve the Notification Preference information of the authenticated user.",
        responses={200: "Notification Preference information retrieved successfully."}
    )
    def get(self, request):
        try:
            user = request.user
            ch = NotificationPreference.objects.get(customer_id=user.id)
            data = [
                {
                    "id": ch.id,
                    "email_enabled": ch.email_enabled,
                    "email_marketing": ch.email_marketing,
                    "email_payment": ch.email_payment,
                    "email_subscription": ch.email_subscription,
                    "email_security": ch.email_security,
                    "sms_enabled": ch.sms_enabled,
                    "sms_payment": ch.sms_payment,
                    "sms_security": ch.sms_security,
                    "push_enabled": ch.push_enabled,
                    "push_marketing": ch.push_marketing,
                    "push_payment": ch.push_payment,
                    "push_subscription": ch.push_subscription,
                    "push_security": ch.push_security
                }
            ]
            return Response(data, status=status.HTTP_200_OK)
        except NotificationPreference.DoesNotExist:
            return Response({"error": "No Notification Preference found."}, status=status.HTTP_404_NOT_FOUND)

    
    @swagger_auto_schema(
        operation_description="Notification Read Status Update",
        request_body=UserPreferenceSerializer,
        responses={200: "Notification Read Status Updated Successfully", 400: "Validation Error"}
    )
    def put(self, request):
        try:
            data = JSONParser().parse(request)
            serializer = UserPreferenceSerializer(data=data)
            mv = NotificationPreference.objects.get(customer_id=request.user.id)
            if not serializer.is_valid():
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            
            with transaction.atomic():
                v_data = serializer.validated_data
                
                mv.email_enabled = v_data.get('email_enabled')
                mv.email_marketing = v_data.get('email_marketing')
                mv.email_payment = v_data.get('email_payment')
                mv.email_subscription = v_data.get('email_subscription')
                mv.email_security = v_data.get('email_security')
                mv.sms_enabled = v_data.get('sms_enabled')
                mv.sms_payment = v_data.get('sms_payment')
                mv.sms_security = v_data.get('sms_security')
                mv.push_enabled = v_data.get('push_enabled')
                mv.push_marketing = v_data.get('push_marketing')
                mv.push_payment = v_data.get('push_payment')
                mv.push_subscription = v_data.get('push_subscription')
                mv.push_security = v_data.get('push_security')
                mv.save()
                return Response({'message': 'Notification Preference Updated Successfully'}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)