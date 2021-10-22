from django.urls import path
from .views import (
    ShopHomePage,
)

app_name = 'Eirmon_shop'

urlpatterns =[
    path('', ShopHomePage, name='Eirmon_shop_homepage'),
]