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


def get_exchange_rate(from_currency, to_currency):
    if from_currency == to_currency:
        return 1.0

    symbol = f"{from_currency}{to_currency}"
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
    print(url)
    response = requests.get(url)
    data = response.json()
    if 'price' in data:
        return float(data['price'])
    raise ValueError("Invalid currency pair")


def exchange_view(request):
    if request.method == 'POST':
        form = ExchangeForm(request.POST)
        if form.is_valid():
            try:
                from_curr = form.cleaned_data['from_currency']
                to_curr = form.cleaned_data['to_currency']
                amount = form.cleaned_data['amount']

                rate = get_exchange_rate(from_curr, to_curr)
                received = amount * rate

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
                    'rate': rate
                })

            except Exception as e:
                error = f"Error: {str(e)}"
                return render(request, 'exchange/exchange.html', {'form': form, 'error': error})
    else:
        form = ExchangeForm()

    return render(request, 'exchange/exchange.html', {'form': form})


def get_rate(request, from_currency, to_currency):
    try:
        if from_currency == 'USDT':
            from_currency, to_currency = to_currency, from_currency
            rate = 1 / get_exchange_rate(from_currency, to_currency)
        else:
            rate = get_exchange_rate(from_currency, to_currency)

        return JsonResponse({'rate': rate})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)
