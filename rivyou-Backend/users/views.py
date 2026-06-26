from django.shortcuts import render

# Create your views here.
from django.contrib.auth import authenticate

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.tokens import (
    RefreshToken
)

from .serializers import RegisterSerializer



class RegisterView(APIView):

    permission_classes = []

    def post(self, request):

        serializer = RegisterSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        user = serializer.save()

        refresh = RefreshToken.for_user(user)

        return Response(
            {
                "id": user.id,
                "username": user.username,
                "token": str(refresh.access_token)
            },
            status=status.HTTP_201_CREATED
        )
    
class LoginView(APIView):

    permission_classes = []

    def post(self, request):

        username = request.data.get(
            "username"
        )

        password = request.data.get(
            "password"
        )

        user = authenticate(
            username=username,
            password=password
        )

        if not user:
            return Response(
                {
                    "error":
                    "Invalid credentials"
                },
                status=status.HTTP_401_UNAUTHORIZED
            )

        refresh = RefreshToken.for_user(user)

        return Response(
            {
                "token":
                str(refresh.access_token),

                "refresh":
                str(refresh),

                "user": {
                    "id": user.id,
                    "username": user.username
                }
            }
        )

class LogoutView(APIView):

    def post(self, request):

        try:

            refresh_token = request.data[
                "refresh"
            ]

            token = RefreshToken(
                refresh_token
            )

            token.blacklist()

            return Response(
                {
                    "message":
                    "Logged out successfully"
                }
            )

        except Exception:

            return Response(
                {
                    "error":
                    "Invalid token"
                },
                status=400
            )