from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from .serializers import SignupSerializer,LoginSerialzer,UserProfileSerializer
from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from .models import *
from docx2pdf import convert




class UserSignup(APIView):
    permission_classes = [AllowAny] 
    def post(self,request):
        serializer = SignupSerializer(data = request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({"message" : "User Created"}, status = status.HTTP_201_CREATED )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserLogin(APIView):
    permission_classes = [AllowAny] 
    def post(self,request):
        serializer = LoginSerialzer(data = request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            refresh = RefreshToken.for_user(user)
            return Response({
                "refresh": str(refresh),
                "access": str(refresh.access_token),
                "username": user.username,
                "email": user.email
            })


        return JsonResponse({"error" : "Invalid credentials"})



class UserLogout(APIView):
    def post(self,request):
        try:
            refresh_token = request.data.get("refresh")
            
            if not refresh_token:
                return Response({"error": "No token provided"})
                
            token = RefreshToken(refresh_token)
            token.blacklist()
            
            return Response({"message": "Logged out successfully"})
            
        except Exception as e:
            print("ERROR:", str(e))
            return Response({"error": "Invalid or expired token"})




class DashboardAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        profile = get_object_or_404(UserProfile, user=request.user)
        serializer = UserProfileSerializer(profile)
        return Response(serializer.data, status=status.HTTP_200_OK)


    def patch(self,request):
        profile = get_object_or_404(UserProfile, user=request.user)
        serializer = UserProfileSerializer(profile,data = request.data,partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

















def home_page(request):
    return render (request,"home.html")

def signup_page(request):
    return render (request,"signup.html")

def login_page(request):
    return render (request,"login.html")

def user_dashboard(request):
    return render (request,"userdashboard.html")

def file_convert(request):
    return render (request, "file_convert.html")



