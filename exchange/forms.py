from django import forms
from .models import Currency


class ExchangeForm(forms.Form):
    from_currency = forms.ModelChoiceField(queryset=Currency.objects.all())
    to_currency = forms.ModelChoiceField(queryset=Currency.objects.all())
    amount = forms.DecimalField(min_value=0.00000001, max_digits=20, decimal_places=8)

    def __init__(self, *args, **kwargs):
        response = super().__init__(*args, **kwargs)
        self.fields['from_currency'].widget.attrs.update({
            'class': 'form-control'
        })
        self.fields['to_currency'].widget.attrs.update({
            'class': 'form-control'
        })
        self.fields['amount'].widget.attrs.update({
            'class': 'form-control'
        })

