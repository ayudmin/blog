from django.contrib import admin
from django.urls import path, include
from Eirmon_auth.views import UserLogin, UserSignUp, UserLogout

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Eirmon_root.urls')),
    path('login/', UserLogin, name='login'),
    path('signup/', UserSignUp, name='signup'),
    path('logout/', UserLogout, name='logout'),
    path('shops/', include('Eirmon_shop.urls')),
    path('credit/', include('Eirmon_credit.urls')),
    path('exchange/', include('Eirmon_exchange.urls')),
    path('donate/', include('Eirmon_donation.urls')),
]
