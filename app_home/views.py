from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.views import PasswordChangeView


class HomeView(TemplateView):
    template_name = 'app_home/home_base.html'


class SettingsView(PasswordChangeView):
    template_name = 'app_home/settings.html'


class HistoryView(TemplateView):
    template_name = 'app_home/history.html'
