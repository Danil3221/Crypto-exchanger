# forms.py
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, PasswordResetForm, SetPasswordForm, SetPasswordMixin


class LoginForm(AuthenticationForm):
    username = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@mail.com',
            'autocomplete': 'email',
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
        }),
    )

    agree_to_terms = forms.BooleanField(
        required=True,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        error_messages={'required': 'Вы должны принять условия сервиса'}
    )

    class Meta:
        model = get_user_model()
        fields = 'email', 'agree_to_terms'

    def clean_email(self):
        email = self.cleaned_data['email']

        # Проверяем уникальность только среди активных пользователей
        queryset = get_user_model().objects.filter(email=email, is_active=True)

        if self.instance.pk:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise forms.ValidationError("Email занят активным пользователем.")

        return email

    def validate_unique(self):
        # Пропускаем стандартную проверку уникальности для поля email
        # (остальные проверки unique выполняются)
        exclude = self._get_validation_exclusions()
        exclude.add('email')  # Исключаем email из стандартной проверки
        try:
            self.instance.validate_unique(exclude=exclude)
        except forms.ValidationError as e:
            self._update_errors(e)


class CustomPasswordResetForm(PasswordResetForm):
    email = forms.EmailField(label='Email', max_length=254,
                             widget=forms.EmailInput(attrs={'class': 'form-control',
                                                            'placeholder': 'example@mail.com',
                                                            'auto_complete': 'email'}))
