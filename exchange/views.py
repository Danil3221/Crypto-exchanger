from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views import View

from .models import Currency, Exchange
from .forms import ExchangeForm
import requests


def fetch_rates():
    # Пример: Используем CoinGecko API для получения курсов BTC и ETH к USD
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
    response = requests.get(url).json()

    btc_rate = response['bitcoin']['usd']
    eth_rate = response['ethereum']['usd']

    # Обновляем курсы в базе данных
    Currency.objects.update_or_create(symbol='BTC', defaults={'name': 'Bitcoin', 'rate': btc_rate})
    Currency.objects.update_or_create(symbol='ETH', defaults={'name': 'Ethereum', 'rate': eth_rate})


def index(request):
    fetch_rates()  # Обновляем курсы при каждом запросе (для примера)

    if request.method == 'POST':
        form = ExchangeForm(request.POST)
        if form.is_valid():
            from_currency = form.cleaned_data['from_currency']
            to_currency = form.cleaned_data['to_currency']
            amount = form.cleaned_data['amount']

            # Конвертация: from_currency → USD → to_currency
            usd_amount = amount * from_currency.rate
            converted_amount = usd_amount / to_currency.rate

            # Сохраняем операцию
            Exchange.objects.create(
                user=request.user,
                from_currency=from_currency,
                to_currency=to_currency,
                amount=amount,
                converted_amount=converted_amount
            )

            return redirect('history')
    else:
        form = ExchangeForm()

    return render(request, 'exchange/index.html', {'form': form})


def about_us(request):
    return render(request, 'exchange/about-us.html')


def history(request):
    exchanges = Exchange.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'exchange/history.html', {'exchanges': exchanges})


class AboutUsView(View):
    template_name = 'exchange/about-us.html'

    def get(self, request):
        return render(request, self.template_name)

