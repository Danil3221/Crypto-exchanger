from django.contrib import admin
from django.contrib.auth import get_user_model


@admin.register(get_user_model())
class BuyerAdmin(admin.ModelAdmin):
    list_display = ('email', 'agree_to_terms', 'is_active')


