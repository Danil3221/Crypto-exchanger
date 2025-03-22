from django.contrib import messages
from django.contrib.auth import logout, authenticate, login
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views import View
from django.contrib.auth.views import LoginView, LogoutView

from app_users.forms import LoginForm, RegisterForm


class CustomLogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('index')


class CustomLoginView(LoginView):
    template_name = 'app_users/login.html'
    redirect_authenticated_user = True
    form_class = LoginForm


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(request, username=username, password=password)
            login(request, user)
            messages.success(request, f'Аккаунт {username} успешно создан!')
            return redirect('app_users:login')
    else:
        form = RegisterForm()
    return render(request, 'app_users/register.html', {'form': form})