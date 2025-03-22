from django.urls import path

from app_reference.views import AboutUsView, TermsView

app_name = 'app_reference'


urlpatterns = [
    path('aboutus/', AboutUsView.as_view(), name='about-us'),
    path('terms/', TermsView.as_view(), name='terms'),
]