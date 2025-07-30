from django.core.management import BaseCommand
from exchange.models import Assets


class Command(BaseCommand):
    def handle(self, *args, **options):
        self.stdout.write('Create assets')

        assets = (
            {'name': 'Bitcoin', 'code': 'BTC', 'type_active': 'crypto'},
            {'name': 'Ethereum', 'code': 'ETH', 'type_active': 'crypto'},
            {'name': 'Binance Coin', 'code': 'BNB', 'type_active': 'crypto'},
            {'name': 'Solana', 'code': 'SOL', 'type_active': 'crypto'},

            {'name': 'USDT Tether TRC20', 'code': 'USDT', 'type_active': 'crypto'},

        )

        for asset in assets:
            currency_added, _ = Assets.objects.get_or_create(
                name=asset['name'],
                code=asset['code'],
                type_active=asset['type_active']
            )
            if currency_added:
                self.stdout.write(self.style.SUCCESS(f'Currency: {asset["name"]} added'))


