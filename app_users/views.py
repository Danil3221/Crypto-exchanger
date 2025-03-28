from django.contrib import messages
from django.contrib.auth import logout, authenticate, login
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views import View
from django.contrib.auth.views import LoginView
from django.views.generic import CreateView

from app_users.forms import LoginForm, RegisterForm
# from app_users.models import Profile


class CustomLogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('app_users:login')


class CustomLoginView(LoginView):
    template_name = 'app_users/login.html'
    form_class = LoginForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        messages.success(self.request, 'Вы успешно вошли в аккаунт')
        return super().form_valid(form)


class CustomRegisterView(CreateView):
    form_class = RegisterForm
    success_url = reverse_lazy('app_users:login')
    template_name = 'app_users/register.html'

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Подтвердите почту, чтобы завершить регистрацию. Нажмите на ссылку в письме.')

        return response
