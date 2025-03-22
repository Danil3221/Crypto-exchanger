from django import template
from django.urls import reverse_lazy

register = template.Library()


@register.simple_tag
def render_service_link():
    url = reverse_lazy('exchange:index')
    return f'<a href="{url}">Pulse Shift</a>'


@register.simple_tag
def get_url_domain():
    url = reverse_lazy('exchange:index')
    return f'<a href="{url}">www.pulseshift.cc</a>'
