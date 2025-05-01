from django.urls import path
from app_users.views import (CustomLogoutView, CustomLoginView, CustomRegisterView, registration_confirm,
                             CustomPasswordResetView, HomeView, SettingsView, HistoryView)

app_name = 'app_users'

urlpatterns = [
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('register/', CustomRegisterView.as_view(), name='register'),
    path('registration_confirm/<token>/', registration_confirm, name='registration_confirm'),

    path('password_reset/', CustomPasswordResetView.as_view(), name='password_reset'),

    path('home/', HomeView.as_view(), name='home'),
    path('settings/', SettingsView.as_view(), name='settings'),
    path('history/', HistoryView.as_view(), name='history'),
]
