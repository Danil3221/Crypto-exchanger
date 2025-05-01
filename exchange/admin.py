from django.contrib import admin
from .models import Currency, ExchangeOrder


@admin.register(Currency)
class CurrencyAdmin(admin.ModelAdmin):
    list_display = ('name', 'symbol', 'rate')


@admin.register(ExchangeOrder)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('user', 'from_currency', 'to_currency', 'amount', 'received_amount', 'timestamp', 'status',)
    # def user(self, obj):
    #     if obj.username is not None:
    #         return obj.username
    #     else:
    #         return 'Anonymous'
    #
    # def currency_from(self, obj):
    #     return obj.currency_from.symbol
    #
    # def currency_to(self, obj):
    #     return obj.currency_to.symbol

