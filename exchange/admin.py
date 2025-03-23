from django.contrib import admin
from .models import Currency, Order


@admin.register(Currency)
class CurrencyAdmin(admin.ModelAdmin):
    list_display = ('name', 'symbol', 'rate')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'currency_from', 'currency_to', 'amount_from', 'amount_to', 'created_at')

    def user(self, obj):
        if obj.username is not None:
            return obj.username
        else:
            return 'Anonymous'

    def currency_from(self, obj):
        return obj.currency_from.symbol

    def currency_to(self, obj):
        return obj.currency_to.symbol

