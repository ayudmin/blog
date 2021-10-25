from django.shortcuts import render
from Eirmon_credit.models import Balance, Transaction, SystemBalance, Agent
import datetime
from django.core.exceptions import ObjectDoesNotExist
from django.contrib.auth.decorators import login_required


def Eirmon_Home_Page(request):
    return render(request, 'Eirmon_root/home.html')

@login_required
def Eirmon_Dashboard_Page(request):
    user = request.user
    user_cash = Balance.objects.get(user=user)
    date = datetime.date.today()
    user = request.user
    transactions = Transaction.objects.filter(user=user)
    transaction_num = 0
    pounds = 'pounds'
    for transaction in transactions:
        transaction_num += 1
    transaction_num
    if transaction_num >= 1:
        user_transaction_count = transaction_num
    else:
        user_transaction_count = 0

    try:
        agent = Agent.objects.get(user=user)
        agent_system_balance = SystemBalance.objects.get(agent=agent)
        user_cash = Balance.objects.get(user=request.user)
        if agent and agent_system_balance:
            context = {
                'transactions':user_transaction_count,
                'user_transactions': transactions,
                'user_point': user_cash.user_points,
                'user_usd': user_cash.usd_balance,
                'user_balance': user_cash.balance,
                'agent': agent,
                'system_balance': agent_system_balance,
                'date': date,
                'pounds':pounds
            }
            return render(request, 'Eirmon_root/dashboard.html', context)
        else:
            context = {
                'transactions':user_transaction_count,
                'user_transactions': transactions,
                'user_point': user_cash.user_points,
                'user_usd': user_cash.usd_balance,
                'user_balance': user_cash.balance,
                'date': date
            }
            return render(request, 'Eirmon_root/dashboard.html', context)
    except ObjectDoesNotExist:
        context = {
            'transactions': user_transaction_count,
            'user_transactions': transactions,
            'user_point': user_cash.user_points,
            'user_usd': user_cash.usd_balance,
            'user_balance': user_cash.balance,
            'date': date
        }
        return render(request, 'Eirmon_root/dashboard.html', context)