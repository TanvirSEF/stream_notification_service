import requests
from datetime import datetime
from django.shortcuts import render, get_object_or_404
from home.models import *
from django.db import transaction
from superadmin.serializers import *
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


class AdminNotificationAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUserRole]

    @swagger_auto_schema(
        operation_description="Retrieve the Genre information of the authenticated user.",
        responses={200: "Genre information retrieved successfully."}
    )
    def get(self, request):
        try:
            user = request.user
            content = Notification.objects.all()
            data = [
                {
                    "id": ch.id,
                    "user_id": ch.customer_id,
                    "notification_type": ch.notification_type,
                    "notification_channel": ch.notification_channel,
                    "name": ch.name,
                    "body": ch.body,
                    "created_at": ch.created_at,
                    "updated_at": ch.updated_at,
                } for ch in content
            ]
            return Response(data, status=status.HTTP_200_OK)
        except Notification.DoesNotExist:
            return Response({"error": "No Notification found."}, status=status.HTTP_404_NOT_FOUND)


    @swagger_auto_schema(
        operation_description="Notification Creation",
        request_body=AdminNotificationSerializer,
        responses={201: "Notification Send Successfully", 400: "Validation Error"}
    )
    def post(self, request):
        try:
            data = JSONParser().parse(request)
            serializer = AdminNotificationSerializer(data=data)
            
            if not serializer.is_valid():
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            
            with transaction.atomic():
                v_data = serializer.validated_data
                
                mv = Notification()
                mv.customer_id = v_data.get('user_id')
                mv.notification_type = v_data.get('notification_type')
                mv.notification_channel = v_data.get('notification_channel')
                mv.name = v_data.get('name')
                mv.body = v_data.get('body')
                mv.save()
                return Response({'message': 'Notification Send Successfully'}, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class AdminNotificationSingleAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUserRole]

    @swagger_auto_schema(
        operation_description="Retrieve the Genre information of the authenticated user.",
        responses={200: "Genre information retrieved successfully."}
    )
    def get(self, request, id):
        try:
            user = request.user
            ch = Notification.objects.get(id=id)
            data = [
                {
                    "id": ch.id,
                    "user_id": ch.customer_id,
                    "notification_type": ch.notification_type,
                    "notification_channel": ch.notification_channel,
                    "name": ch.name,
                    "body": ch.body,
                    "created_at": ch.created_at,
                    "updated_at": ch.updated_at,
                }
            ]
            return Response(data, status=status.HTTP_200_OK)
        except Notification.DoesNotExist:
            return Response({"error": "No Notification found."}, status=status.HTTP_404_NOT_FOUND)


    @swagger_auto_schema(
        operation_description="Delete notification",
        responses={204: "Deleted successfully"}
    )
    def delete(self, request, id):
        notification_obj = get_object_or_404(Notification, id=id)
        notification_obj.delete()
        return Response({'message': 'Notification deleted successfully'}, status=status.HTTP_204_NO_CONTENT)
