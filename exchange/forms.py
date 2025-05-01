from django import forms
from .models import Currency

# class ExchangeForm(forms.Form):
#     from_currency = forms.ModelChoiceField(queryset=Currency.objects.all())
#     to_currency = forms.ModelChoiceField(queryset=Currency.objects.all())
#     amount = forms.DecimalField(min_value=0.00000001, max_digits=20, decimal_places=8)
#
#     def __init__(self, *args, **kwargs):
#         response = super().__init__(*args, **kwargs)
#         self.fields['from_currency'].widget.attrs.update({
#             'class': 'form-control'
#         })
#         self.fields['to_currency'].widget.attrs.update({
#             'class': 'form-control'
#         })
#         self.fields['amount'].widget.attrs.update({
#             'class': 'form-control'
#         })


from django import forms

CURRENCY_CHOICES = [
    ('BTC', 'Bitcoin'),
    ('ETH', 'Ethereum'),
    ('USDT', 'Tether'),
    ('BNB', 'Binance Coin'),
]


class ExchangeForm(forms.Form):
    from_currency = forms.ChoiceField(choices=CURRENCY_CHOICES)
    from_ammount = forms.FloatField(min_value=0.0001)
    to_currency = forms.ChoiceField(choices=CURRENCY_CHOICES)
    to_ammount = forms.FloatField(min_value=0.0001)
    amount = forms.FloatField(min_value=0.0001)

    def __init__(self, *args, **kwargs):
        response = super().__init__(*args, **kwargs)
        self.fields['from_currency'].widget.attrs.update({
            'class': 'form-control'
        })
        self.fields['from_ammount'].widget.attrs.update({
            'class': 'form-control'
        })
        self.fields['to_currency'].widget.attrs.update({
            'class': 'form-control'
        })
        self.fields['to_ammount'].widget.attrs.update({
            'class': 'form-control',
        })
        self.fields['to_ammount'].disabled = True
        self.fields['amount'].widget.attrs.update({
            'class': 'form-control'
        })