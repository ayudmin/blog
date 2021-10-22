from django.urls import path
from .views import CreditHomePage, Points_Purchase, CreditView, AgentCredit, AgentDebit, User_Deposit, User_withdraw

app_name = 'Eirmon_credit'

urlpatterns = [
    path('', CreditHomePage, name='Eirmon_credit_homepage'),
    path('deposit/', User_Deposit, name='Eirmon_credit_deposit'),
    path('withdraw/', User_withdraw, name='Eirmon_credit_withdraw'),
    path('transfer/', CreditView, name='Eirmon_credit_credit'),
    path('admin/credit/', AgentCredit, name='Eirmon_credit_admin'),
    path('admin/credit/debit/', AgentDebit, name='Eirmon_credit_debit_admin'),
    path('purchase/', Points_Purchase, name='Eirmon_credit_points_purchase'),
]