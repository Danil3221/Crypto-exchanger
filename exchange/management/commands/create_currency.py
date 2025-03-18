from django.core.management import BaseCommand
from exchange.models import Currency
import requests


class Command(BaseCommand):
    def handle(self, *args, **options):
        self.stdout.write('Create orders')
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
        response = requests.get(url).json()

        btc_rate = response['bitcoin']['usd']
        eth_rate = response['ethereum']['usd']

        currencies = (
            {'name': 'Bitcoin', 'rate': btc_rate, 'symbol': 'BTC'},
            {'name': 'Ethereum', 'rate': eth_rate, 'symbol': 'ETH'}
        )

        for currency in currencies:
            currency_added, _ = Currency.objects.get_or_create(
                name=currency['name'],
                symbol=currency['symbol'],
                rate=currency['rate'],
            )

        self.stdout.write(self.style.SUCCESS(f'Currency: {",".join([c["name"] for c in currencies])} added'))
