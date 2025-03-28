from django.contrib.auth import get_user_model
from django.db import models
from django.contrib.auth.models import User

from crypto_exchange import settings


class Currency(models.Model):
    symbol = models.CharField(max_length=10, unique=True, verbose_name='Символ валюты')  # Например: BTC, ETH
    name = models.CharField(max_length=100, verbose_name='Название валюты')  # Bitcoin, Ethereum
    rate = models.DecimalField(max_digits=20, decimal_places=8, verbose_name='Курс к USD')  # Курс к USD
    last_updated = models.DateTimeField(auto_now=True, verbose_name='Дата обновления курса')

    def __str__(self):
        return f"{self.name} ({self.symbol})"


class Order(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, null=True, blank=True, verbose_name='Пользователь')
    currency_from = models.ForeignKey(Currency, related_name='from_currency', on_delete=models.CASCADE, verbose_name='Валюта отправления')
    currency_to = models.ForeignKey(Currency, related_name='to_currency', on_delete=models.CASCADE, verbose_name='Валюта получения')
    amount_from = models.DecimalField(max_digits=20, decimal_places=8, verbose_name='Сумма отправления')
    amount_to = models.DecimalField(max_digits=20, decimal_places=8, verbose_name='Сумма получения')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания заявки')

    def __str__(self):
        username = self.user.username if self.user else 'Anonymous'
        return f"{username}: {self.amount_from} {self.currency_from.symbol} → {self.amount_to} {self.currency_to.symbol}"