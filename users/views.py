from django.shortcuts import render
from django.contrib.auth import get_user_model

from rest_framework.views import APIView
from rest_framework import status, generics
from rest_framework.permissions import AllowAny
from django.contrib.auth import authenticate, logout
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import UserSerializer,LoginSerializer,LogoutSerializer

from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import GenericAPIView
from rest_framework import generics, status
from rest_framework.response import Response
from django.contrib.auth import get_user_model


# Create your views here.

User = get_user_model()

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            user = serializer.save()
            print(user,'-user')




            refresh = RefreshToken.for_user(user)
            refresh_token = str(refresh)
            access_token = str(refresh.access_token)
            print(refresh_token)
            response_data ={
                'user': UserSerializer(user).data,
                'refresh_token': refresh_token,
                'access_token': access_token
            }
            return Response (response_data, status=status.HTTP_201_CREATED)   
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST) 
class LoginView(APIView):
    #queryset = User.objects.all()
    serializer_class = LoginSerializer
    permission_classes = [AllowAny]
    def post(self,request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data.get('username')
        password = serializer.validated_data.get('password')
        print(username,password,'-account')
        
        user = authenticate(
            username = username,
            password = password
        )
        print(serializer.data,'-serializer')
        print(user,'-user')
        if user:
            refresh = RefreshToken.for_user(user)
            user_data = UserSerializer(user).data
            print(user_data,'-user_data')
            refresh_token = str(refresh)
            access_token = str(refresh.access_token)
            return Response({
                'refresh': str(refresh_token),
                'access': str(access_token),
                'user': user_data
            })
        return Response(serializer.errors)

class LogoutView(GenericAPIView):
    serializer_class = LogoutSerializer

    def post(self,request):
        serializer = self.get_serializer(data=request.data)

        print(serializer,'-requestdataaaaaa')
        refresh_token = request.data["refresh"]
        token = RefreshToken(refresh_token)
        
        token.blacklist()
        return Response(status=status.HTTP_204_NO_CONTENT)

class UserDetailView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        return Response({
         "username": request.user.username,   
         "email": request.user.email
        })
        