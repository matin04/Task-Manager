from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from .serializers import *
from .token import get_token
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import logout


class RegisterView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            tokens = get_token(user)
            return Response({
                'message':'Ползовател успешно зарегистрирован',
                'tokens': tokens
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class LoginView(APIView):
    permission_classes=[AllowAny]
    
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            tokens = get_token(user)
            return Response({
                'message':'Вы успешно вошли в систему',
                'tokens': tokens
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class LogoutView(APIView):
    permission_classes=[IsAuthenticated]
    def post(self, request):
        logout(request)
        return Response({'message':'Вы успешно вышли из системы'}, status=status.HTTP_200_OK)