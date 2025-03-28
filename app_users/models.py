from django.contrib.auth.models import User, AbstractUser, UserManager
from django.db import models


class CustomUserManager(UserManager):
    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")
        return self._create_user(email, password, **extra_fields)

    def _create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Поле email обязательно.")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user


class Buyer(AbstractUser):
    email = models.EmailField("Email", unique=True, )
    agree_to_terms = models.BooleanField(verbose_name='согласие на обработку персональных данных', default=False,
                                         error_messages={
                                             "required": "Вы должны согласиться на обработку персональных данных",
                                         }, )
    username = models.CharField(
        "username",
        max_length=150,
        help_text=
        "Обязательно. Не более 150 символов. Только буквы, цифры и @/./+/-/_."
        ,
        validators=[AbstractUser.username_validator],
        error_messages={
            "unique": "Пользователь с таким именем уже существует.",
        },
        null=True,
        blank=True,
    )

    usermanager = CustomUserManager()
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []


