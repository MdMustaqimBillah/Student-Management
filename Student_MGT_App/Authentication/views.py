from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from .serializers import UserSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

# Create your views here.

class RegisterUserView(CreateAPIView):
    permission_classes = (AllowAny,)
    serializer_class = UserSerializer

class UserTokenObtainPairView(TokenObtainPairView):
    permission_classes = (AllowAny,)