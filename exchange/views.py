from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views import View

from .forms import ExchangeForm
import requests

import requests
from django.shortcuts import render, redirect
from .forms import ExchangeForm
from .models import ExchangeOrder


# views.py (модифицированная функция get_exchange_rate)
def get_exchange_rate(from_currency, to_currency):
    try:
        # Получаем цены обеих валют в USDT
        def get_usdt_price(currency):
            if currency == 'USDT':
                return 1.0
            symbol = f"{currency}USDT"
            response = requests.get(f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}")
            data = response.json()
            return float(data['price']) if 'price' in data else None

        from_price = get_usdt_price(from_currency)
        to_price = get_usdt_price(to_currency)

        if not from_price or not to_price:
            raise ValueError("Не удалось получить курс для сравнения")

        # Определяем базовую валюту (более дорогую)
        if from_price >= to_price:
            base_currency = from_currency
            quote_currency = to_currency
            rate = from_price / to_price
        else:
            base_currency = to_currency
            quote_currency = from_currency
            rate = to_price / from_price

        return {
            'rate': rate,
            'base': base_currency,
            'quote': quote_currency,
            'is_reversed': base_currency != from_currency
        }

    except Exception as e:
        raise ValueError(f"Ошибка получения курса: {str(e)}")


def exchange_view(request):
    if request.method == 'POST':
        form = ExchangeForm(request.POST)
        if form.is_valid():
            try:
                from_curr = form.cleaned_data['from_currency']
                to_curr = form.cleaned_data['to_currency']
                amount = form.cleaned_data['amount']

                rate_data = get_exchange_rate(from_curr, to_curr)
                received = amount * rate_data['rate']

                order = ExchangeOrder(
                    user=request.user,
                    from_currency=from_curr,
                    to_currency=to_curr,
                    amount=amount,
                    received_amount=received
                )
                order.save()

                return render(request, 'exchange/exchange_result.html', {
                    'order': order,
                    'rate_data': rate_data
                })

            except Exception as e:
                error = f"Error: {str(e)}"
                return render(request, 'exchange/exchange.html', {'form': form, 'error': error})
        return render(request, 'exchange/exchange.html', {'form': form})

    else:
        form = ExchangeForm()

    return render(request, 'exchange/exchange.html', {'form': form})


def get_rate(request, from_currency, to_currency):
    try:
        rate_data = get_exchange_rate(from_currency, to_currency)
        return JsonResponse({
            'rate': rate_data['rate'],
            'base': rate_data['base'],
            'quote': rate_data['quote'],
            'inverse': rate_data['is_reversed']
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)
