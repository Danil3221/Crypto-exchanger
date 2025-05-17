from django.contrib import admin
from .models import Assets, ExchangeOrder


@admin.register(Assets)
class CurrencyAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'type_active')


@admin.register(ExchangeOrder)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('user', 'from_currency', 'to_currency', 'amount', 'received_amount', 'timestamp', 'status',)
