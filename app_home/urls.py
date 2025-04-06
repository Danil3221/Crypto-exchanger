from django.urls import path
from .views import HomeView, SettingsView, HistoryView

app_name = 'app_home'

urlpatterns = [
    path('home/', HomeView.as_view(), name='home'),
    path('settings/', SettingsView.as_view(), name='settings'),
    path('history/', HistoryView.as_view(), name='history'),
]