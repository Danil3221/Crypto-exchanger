# forms.py
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm


class LoginForm(AuthenticationForm):
    username = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@mail.com',
        }),
        error_messages={'required': 'Введите ваш логин',
                        'invalid': 'Неверный формат электронной почты',
                        'unique': 'Введите правильный адрес электронной почты'})

    password = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Пароль',
            'autocomplete': 'current-password',
        }
        ))

    class Meta:
        model = get_user_model()
        fields = 'email', 'password'


class RegisterForm(forms.ModelForm):
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@mail.com'
        })

    )

    agree_to_terms = forms.BooleanField(
        required=True,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        error_messages={'required': 'Вы должны принять условия сервиса'}
    )

    class Meta:
        model = get_user_model()
        fields = 'email', 'agree_to_terms'
