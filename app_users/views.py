import secrets
import string
import uuid

from django.contrib import messages
from django.contrib.auth import logout, login
from django.core.cache import cache
from django.core.mail import send_mail
from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views import View
from django.contrib.auth.views import LoginView, PasswordResetView, PasswordChangeView
from django.views.generic import FormView, TemplateView

from app_users.forms import LoginForm, RegisterForm, CustomPasswordResetForm
from app_users.models import Buyer
from crypto_exchange import settings


class HomeView(TemplateView):
    template_name = 'home/home_base.html'


class SettingsView(PasswordChangeView):
    template_name = 'home/settings.html'


class HistoryView(TemplateView):
    template_name = 'home/history.html'


class CustomLogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('app_users:login')


class CustomLoginView(LoginView):
    form_class = LoginForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        messages.success(self.request, 'Вы успешно вошли в аккаунт')
        return super().form_valid(form)


class CustomPasswordResetView(PasswordResetView):
    form_class = CustomPasswordResetForm


class CustomRegisterView(FormView):
    form_class = RegisterForm
    success_url = reverse_lazy('app_users:login')
    template_name = 'registration/register.html'

    def form_valid(self, form):
        buyer, created = Buyer.objects.get_or_create(email=form.cleaned_data['email'],
                                                     agree_to_terms=form.cleaned_data['agree_to_terms'])
        new_password = None

        if created:
            alphabet = string.ascii_letters + string.digits
            new_password = ''.join(secrets.choice(alphabet) for i in range(10))
            buyer.set_password(new_password)
            buyer.save(update_fields=['password', ])
        if new_password or buyer.is_active is False:
            token = uuid.uuid4().hex
            redis_key = settings.DV_USER_AGREE_TO_TERMS_KEY.format(token=token)
            cache.set(redis_key, {'buyer_id': buyer.id}, timeout=settings.DV_USER_AGREE_TO_TERMS_TIMEOUT)

            confirm_link = self.request.build_absolute_uri(
                reverse_lazy(
                    'app_users:registration_confirm', kwargs={'token': token}
                )
            ).replace('localhost', '192.168.1.108')
            message = f'Перейдите по ссылке для подтверждения регистрации: {confirm_link}\n'
            if new_password:
                message += f'\nВаш пароль: {new_password}\n'
            else:
                message += '\nВаш пароль в первом письме'

            send_mail(subject='Подтверждение регистрации',
                      message=message,
                      from_email=settings.DEFAULT_FROM_EMAIL,
                      recipient_list=[buyer.email])

        messages.success(self.request,
                         'Подтвердите почту, чтобы завершить регистрацию. '
                         'Нажмите на ссылку в письме. '
                         'Дейстие будет доступно в течение 5 минут.')
        response = super().form_valid(form)

        return response


def registration_confirm(request, token):
    redis_key = settings.DV_USER_AGREE_TO_TERMS_KEY.format(token=token)
    buyer_info = cache.get(redis_key) or {}

    if buyer_id := buyer_info.get('buyer_id'):
        buyer = get_object_or_404(Buyer, id=buyer_id)
        buyer.is_active = True
        buyer.save(update_fields=['is_active', ])
        login(request, buyer, backend='django.contrib.auth.backends.ModelBackend')
        messages.success(request, 'Ваш аккаунт успешно активирован!)')
        return redirect(to=reverse_lazy('app_users:login'))
    else:
        messages.error(request, 'Ссылка уже не действительна. Повторите регистрацию.')

        return redirect(to=reverse_lazy('app_users:register'))
