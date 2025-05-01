from django.urls import path
from . import views


app_name = 'exchange'

urlpatterns = [
    path('', views.exchange_view, name='index'),
    path('get_rate/<str:from_currency>/<str:to_currency>/', views.get_rate, name='get_rate'),
]
