from django import forms
from .models import Assets

from django import forms


class ExchangeForm(forms.Form):
    from_currency = forms.ModelChoiceField(queryset=Assets.objects.all(), empty_label=None,
                                           to_field_name='code',
                                           initial='USDT')
    from_amount = forms.FloatField(min_value=0.0001, initial=80000)
    to_currency = forms.ModelChoiceField(queryset=Assets.objects.all(), empty_label=None,
                                         to_field_name='code',
                                         initial='BTC')
    to_amount = forms.FloatField(min_value=0.0001)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['from_currency'].widget.attrs.update({
            'class': 'form-control'
        })

        self.fields['from_amount'].widget.attrs.update({
            'class': 'form-control'
        })
        self.fields['to_currency'].widget.attrs.update({
            'class': 'form-control'
        })
        self.fields['to_amount'].widget.attrs.update({
            'class': 'form-control',
        })
        self.fields['to_amount'].widget.attrs['readonly'] = True
        self.fields['to_amount'].widget.attrs['style'] = "background-color: #e9ecef;"
