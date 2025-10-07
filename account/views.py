from django.shortcuts import render
from rest_framework import generics
from rest_framework.authtoken.admin import User
from rest_framework.response import Response
from rest_framework.views import APIView

from account.serializers import CustomUserSerializer


from django.contrib.auth import authenticate
from .token import create_access_token, create_refresh_token
# Create your views here.


class RegisterCustomUser(generics.CreateAPIView):
    serializer_class = CustomUserSerializer
    queryset = User.objects.all()



class LoginView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)
        if not user:
            return Response({'error': 'Login yoki parol noto‘g‘ri'}, status=401)

        access = create_access_token(user.id)
        refresh = create_refresh_token(user.id)

        return Response({
            'access': access,
            'refresh': refresh
        })

