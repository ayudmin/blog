from django.urls import path
from .views import Exchange_Homepage

app_name = 'Eirmon_exchange'

urlpatterns = [
    path('',Exchange_Homepage, name='Eirmon_exchange_homepage'),
]