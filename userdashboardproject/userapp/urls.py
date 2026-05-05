from django.urls import path
from .views import *
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
urlpatterns = [
    path("", login_page, name = "login_page"),
    path("signup/", signup_page, name = "signup_page"),
    path("user/dashboard/", user_dashboard, name = "userdashboard"),
    path("home/", home_page, name = "home_page"),
    path("file/convert/", file_convert, name = "file_convert")
    
    
]


urlpatterns +=[
    path('api/login/', TokenObtainPairView.as_view()),   
    path('api/refresh/', TokenRefreshView.as_view()), 
    path("api/signup/", UserSignup.as_view(), name = "api_signup"),
    path("api/userlogout/", UserLogout.as_view(), name = "api_userlogout"),
    path("api/userprofile/", DashboardAPI.as_view(), name = "api_userprofile")
]