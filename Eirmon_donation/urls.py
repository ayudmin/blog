from django.urls import path
from .views import Homepage

app_name = 'Eirmon_donation'

urlpatterns = [
    path('', Homepage, name='Eirmon_donation_home')
]