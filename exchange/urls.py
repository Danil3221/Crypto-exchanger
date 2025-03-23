from django.urls import path
from . import views
from .views import ExchangeView

app_name = 'exchange'

urlpatterns = [
    path('', ExchangeView.as_view(), name='index'),
]
