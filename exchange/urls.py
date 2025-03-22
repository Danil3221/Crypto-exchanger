from django.urls import path
from . import views
from .views import AboutUsView

app_name = 'exchange'

urlpatterns = [
    path('', views.index, name='index'),
    path('aboutus/', AboutUsView.as_view(), name='about-us'),
]