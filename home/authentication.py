from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework import exceptions

class StatelessUser:
    def __init__(self, user_id, role):
        self.id = user_id
        self.role = role
        self.is_authenticated = True

    def __str__(self):
        return f"User {self.id}"
    
    @property
    def is_staff(self):
        return self.role == "Admin"

class JWTStatelessAuthentication(JWTAuthentication):
    def get_user(self, validated_token):
        user_id = validated_token.get('user_id')
        role = validated_token.get('role')

        if not user_id:
            raise exceptions.AuthenticationFailed("Token contained no user identifier")

        return StatelessUser(user_id, role)