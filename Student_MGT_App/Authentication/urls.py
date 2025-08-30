from django.urls import path
from .views import RegisterUserView, UserTokenObtainPairView
from rest_framework_simplejwt.views import TokenRefreshView

url_patterns = [
    path('register/', RegisterUserView.as_view(), name='register'),
    path('login/', UserTokenObtainPairView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
