from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from .serializers import *
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from rest_framework.permissions import IsAuthenticated

# Create your views here.


class RegisterAPIView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'REGISTARTION is made successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class LoginAPiView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        if not password or not username:
            return Response({"error": "Username or password is empty"}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(request, username=username, password=password)
        if user:
            refresh = RefreshToken.for_user(user=user)
            return Response({"access": str(refresh.access_token), "refresh": str(refresh)})

        return Response({"error": "Error in username or password"}, status=status.HTTP_400_BAD_REQUEST)


class RefreshTokenAPIView(APIView):
    def post(self, request):
        serializer = TokenRefreshSerializer(data=request.data)
        if serializer.is_valid():
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        token = request.data.get('refresh')
        if not token:
            return Response({"error": "Enter refresh token"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            refresh = RefreshToken(token)
            if refresh['user_id'] != request.user.id:
                return Response({"error": "Your token has mistake"}, status=status.HTTP_400_BAD_REQUEST)
            refresh.blacklist()
            return Response({"message": "Logout is made successfuly"}, status=status.HTTP_200_OK)
        except Exception as error:
            return Response({"error": str(error)}, status=status.HTTP_400_BAD_REQUEST)