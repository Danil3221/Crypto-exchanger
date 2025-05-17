from django.contrib.auth import get_user_model
from django.db import models
from django.contrib.auth.models import User

from crypto_exchange import settings


class Assets(models.Model):
    symbol = models.CharField(max_length=10, unique=True, verbose_name='Символ валюты')  # Например: BTC, ETH
    name = models.CharField(max_length=100, verbose_name='Название валюты')  # Bitcoin, Ethereum
    rate = models.DecimalField(max_digits=20, decimal_places=8, verbose_name='Курс к USD')  # Курс к USD
    last_updated = models.DateTimeField(auto_now=True, verbose_name='Дата обновления курса')

    def __str__(self):
        return f"{self.name} ({self.symbol})"


class ExchangeOrder(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    from_currency = models.CharField(max_length=10)
    to_currency = models.CharField(max_length=10)
    amount = models.FloatField()
    received_amount = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending')

    class Meta:
        verbose_name = 'Транзакция'
        verbose_name_plural = 'Транзакции'

    def __str__(self):
        return f"Получаем от пользователя {self.amount} ({self.from_currency}) отдаем {self.received_amount} ({self.to_currency})"