from django.contrib.auth import get_user_model
from django.db import models
from django.contrib.auth.models import User

from crypto_exchange import settings


class Assets(models.Model):
    id = models.AutoField(primary_key=True)
    code = models.CharField(max_length=10, verbose_name='Символ валюты')  # Например: BTC, ETH
    name = models.CharField(max_length=100, verbose_name='Название валюты', unique=True)  # Bitcoin, Ethereum
    type_active = models.CharField(max_length=50, verbose_name='Тип актива',
                                   choices=[('crypto', 'Цифровая валюта'), ('fiat', 'Фиатная валюта')],)

    class Meta:
        verbose_name = 'Актив'
        verbose_name_plural = 'Активы'

    def __str__(self):
        return f"{self.name} ({self.code})"


class ExchangeOrder(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, verbose_name='Пользователь', null=True)
    from_currency = models.ForeignKey(Assets,  related_name='from_currency', on_delete=models.CASCADE,
                                      verbose_name='От пользователя')
    to_currency = models.ForeignKey(Assets, related_name='to_currency', on_delete=models.CASCADE,
                                    verbose_name='К пользователю')
    amount = models.FloatField(verbose_name='Сумма От пользователя')
    received_amount = models.FloatField(verbose_name='Сумма К пользователю')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Время создания заказа')
    status = models.CharField(max_length=20, default='Pending', verbose_name='Статус')

    class Meta:
        verbose_name = 'Транзакция'
        verbose_name_plural = 'Транзакции'

    def __str__(self):
        return f"Получаем от пользователя {self.amount} ({self.from_currency}) отдаем {self.received_amount} ({self.to_currency})"