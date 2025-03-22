from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from app_users import views
from app_users.views import CustomLogoutView, CustomLoginView, CustomRegisterView

app_name = 'app_users'

urlpatterns = [
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    # path('register/', views.register, name='register'),
    path('register/', CustomRegisterView.as_view(), name='register'),
]
