from django.contrib.auth import logout
from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.views import LoginView, LogoutView

from app_users.forms import LoginForm


class CustomLogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('index')


class CustomLoginView(LoginView):
    template_name = 'app_users/login.html'
    redirect_authenticated_user = True
    form_class = LoginForm
