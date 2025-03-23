from django.db import models
from django.contrib.auth.models import User


class Currency(models.Model):
    symbol = models.CharField(max_length=10, unique=True)  # Например: BTC, ETH
    name = models.CharField(max_length=100)  # Bitcoin, Ethereum
    rate = models.DecimalField(max_digits=20, decimal_places=8)  # Курс к USD
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.symbol})"


class Exchange(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    from_currency = models.ForeignKey(Currency, related_name='from_currency', on_delete=models.CASCADE)
    to_currency = models.ForeignKey(Currency, related_name='to_currency', on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=20, decimal_places=8)
    converted_amount = models.DecimalField(max_digits=20, decimal_places=8)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}: {self.amount} {self.from_currency.symbol} → {self.converted_amount} {self.to_currency.symbol}"