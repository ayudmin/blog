from django.urls import path
from .views import Eirmon_Home_Page, Eirmon_Dashboard_Page

app_name = 'Eirmon_root'

urlpatterns = [
    path('', Eirmon_Home_Page, name='Eirmon_root_homepage'),
    path('dashboard/', Eirmon_Dashboard_Page, name='Eirmon_root_dashboardpage'),
]