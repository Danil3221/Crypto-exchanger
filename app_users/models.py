from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='пользователь')
    agree_to_terms = models.BooleanField(verbose_name='согласие на обработку персональных данных', default=False)
