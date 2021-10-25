from django.shortcuts import render, reverse, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Point, Balance, SystemBalance, Agent, Transaction, Deposit, Withdraw
from Eirmon_agent.models import RestrictedUser
from .forms import UserBalanceTopUpForm, UserBalanceDebit, DepositForm, WithdrawForm
from django.core.exceptions import ObjectDoesNotExist
from django.utils.datastructures import MultiValueDictKeyError
import datetime
import random


@login_required
def CreditHomePage(request):
    user = request.user
    if request.method == 'GET':
        context = {
            'form': UserBalanceTopUpForm
        }
        return render(request, 'Eirmon_credit/home.html')
    else:
        # try:
            username = request.POST['username']
            amount = int(request.POST['amount'])
            if user.username != username:
                try:
                    receiver_user = User.objects.get(username=username)
                    sender_user_points = Balance.objects.get(user=user)
                    receiver_user_points = Balance.objects.get(user=receiver_user)
                    if sender_user_points.user_points > 0:
                        if sender_user_points.user_points >= amount > 0:
                            sender_user_points.user_points = sender_user_points.user_points - amount
                            receiver_user_points.user_points = receiver_user_points.user_points + amount
                            sender_user_points.save()
                            receiver_user_points.save()
                            # msg = "Transaction Success"
                            messages.success(request, 'Transfer Successful.')
                            # user = Balance.objects.get(user=user)
                            date = datetime.date.today()
                            transaction = Transaction.objects.create(description='Transfer', date=date,
                                                                     amount=str(amount), user=user,
                                                                     receiver=username)
                            transaction.save()
                            return render(request, 'Eirmon_credit/home.html',
                                          {"balance": sender_user_points.user_points })
                        else:
                            context = {
                                'error': 'amount entered is more than available points or invalid'
                            }
                            return render(request, 'Eirmon_credit/home.html', context)
                    else:
                        context = {
                            'error': 'Insufficient points in account'
                        }
                        return render(request, 'Eirmon_credit/home.html', context)
                except ObjectDoesNotExist:
                    context = {
                        'error': 'Invalid Data or Unknown username'
                    }
                    return render(request, 'Eirmon_credit/home.html', context)
            else:
                context = {
                    'error': 'Transaction Prohibited'
                }
                return render(request, 'Eirmon_credit/home.html', context)

        # except ValueError:
        #     context = {
        #         'error': 'Incomplete Form Submission 1'
        #     }
        #     return render(request, 'Eirmon_credit/home.html', context)

def Points_Purchase(request):
    user_balance = Balance.objects.get(user=request.user)
    user_points = Balance.objects.get(user=request.user)
    print('User Balance is :')
    print(user_balance.balance)
    print('User Points is :')
    print(user_points.user_points)
    return render(request, 'Eirmon_credit/credit_transfer.html')

# Sending money To fellow users
@login_required
def CreditView(request):
    user = request.user
    if request.method == 'GET':
        context = {
            'form': UserBalanceTopUpForm,
        }
        return render(request, 'Eirmon_credit/credit_transfer.html', context)
    else:
        DictKeyError = 'Invalid currency'
        try:
            username = request.POST['username']
            amount = int(request.POST['amount'])
            if request.POST.get('checkbox'):
                if user.username != username:
                    try:
                        currency = request.POST['currency']
                        sender_user = user
                        receiver_user = User.objects.get(username=username)
                        sender_user_balance = Balance.objects.get(user=sender_user)
                        receiver_balance = Balance.objects.get(user=receiver_user)
                        if currency == 'pounds':
                            if sender_user_balance.balance > 0:
                                if sender_user_balance.balance >= amount > 0:
                                    sender_user_balance.balance = sender_user_balance.balance - amount
                                    receiver_balance.balance = receiver_balance.balance + amount
                                    sender_user_balance.save()
                                    receiver_balance.save()
                                    msg = "Transaction Success"
                                    user = Balance.objects.get(user=request.user)
                                    date = datetime.date.today()
                                    transaction = Transaction.objects.create(description='Transfer', date=date, amount=str(amount), user=request.user, receiver=username)
                                    transaction.save()
                                    return render(request, 'Eirmon_credit/transactions.html', {"balance": user.balance, "msg": msg})
                                else:
                                    print('amount entered is more than available balance')
                            else:
                                print('Insufficient funds in account')
                        elif currency == 'dollars':
                            if sender_user_balance.usd_balance > 0:
                                if sender_user_balance.usd_balance >= amount > 0:
                                    sender_user_balance.usd_balance = sender_user_balance.usd_balance - amount
                                    receiver_balance.usd_balance = receiver_balance.usd_balance + amount
                                    sender_user_balance.save()
                                    receiver_balance.save()
                                    msg = "Transaction Success"
                                    user = Balance.objects.get(user=request.user)
                                    date = datetime.date.today()
                                    transaction = Transaction.objects.create(description='Transfer', date=date, amount=str(amount), user=request.user, receiver=username)
                                    transaction.save()
                                    return render(request, 'Eirmon_credit/transactions.html', {"balance": user.balance, "msg": msg})
                                else:
                                    print('amount entered is more than available balance')
                            else:
                                context = {
                                    'error': 'Insufficient funds in account'
                                }
                                return render(request, 'Eirmon_credit/credit_transfer.html', context)
                        elif currency == 'points':
                            if sender_user_balance.user_points > 0:
                                if sender_user_balance.user_points >= amount > 0:
                                    sender_user_balance.user_points = sender_user_balance.user_points - amount
                                    receiver_balance.user_points = receiver_balance.user_points + amount
                                    sender_user_balance.save()
                                    receiver_balance.save()
                                    msg = "Transaction Success"
                                    user = Balance.objects.get(user=request.user)
                                    date = datetime.date.today()
                                    transaction = Transaction.objects.create(description='Transfer', date=date, amount=str(amount), user=request.user, receiver=username)
                                    transaction.save()
                                    return render(request, 'Eirmon_credit/transactions.html', {"balance": user.balance, "msg": msg})
                                else:
                                    print('amount entered is more than available balance')
                            else:
                                context = {
                                    'error': 'Insufficient points in account'
                                }
                                return render(request, 'Eirmon_credit/credit_transfer.html', context)
                        else:
                            print('Account currency can not be verified')
                    except ObjectDoesNotExist:
                        context = {
                            'error': 'Incomplete Form Submission or Unknown username',
                        }
                        return render(request, 'Eirmon_credit/credit_transfer.html', context)
                    except MultiValueDictKeyError:
                        context = {
                            'error': DictKeyError,
                        }
                        return render(request, 'Eirmon_credit/credit_transfer.html', context)
                else:
                    print('Error transaction prohibited')
            else:
                context = {
                    'error_checkbox': 'You must agree our terms and conditions'
                }
                return render(request, 'Eirmon_credit/credit_transfer.html', context)


        except ValueError:
            context = {
                'error': 'Incomplete Form Submission or Unknown username',
            }
            return render(request, 'Eirmon_credit/credit_transfer.html', context)

# Depositing money into user account via Agent
@login_required
def AgentCredit(request):
    user = request.user
    if request.method == 'GET':
        context = {
            'form': UserBalanceTopUpForm,
        }
        return render(request, 'Eirmon_credit/topup.html', context)
    else:
        DictKeyError = 'Invalid currency'
        try:
            username = request.POST['username']
            receiver_user = User.objects.get(username=username)
            amount = int(request.POST['amount'])
            deposit_code_length = len(str(amount))
            if deposit_code_length == 1:
                deposit_code_length += 4
            elif deposit_code_length > 5:
                deposit_code_length = 5
            elif deposit_code_length == 2:
                deposit_code_length += 3
            elif deposit_code_length == 3:
                deposit_code_length += 2
            elif deposit_code_length == 4:
                deposit_code_length += 1
            else:
                deposit_code_length = 5
            deposit_code_length
            characters = list('ABC123DEFG456HIJKL789MNOPQRSTUVWXYZ')
            deposit_code = ''
            depositcodelist = []

            try:
                currency = request.POST['currency']
                agent = Agent.objects.get(user=user)
                system_balance = SystemBalance.objects.get(agent=agent)
                deposits = Deposit.objects.all()

                if deposits:
                    for deposit in deposits:
                        depositcodelist.append(deposit.code)
                        newlist = depositcodelist
                    newlist
                    for x in range(deposit_code_length):
                        deposit_code += random.choice(characters)
                    deposit_code
                    if deposit_code not in newlist:
                        new_deposit_code = deposit_code
                        if user.username != username:
                            try:
                                if system_balance and agent:
                                    if system_balance.currency == 'pounds' and currency == 'pounds':
                                        if system_balance.total > 0:
                                            if system_balance.total >= amount > 0:
                                                    system_balance.total = system_balance.total - amount
                                                    deposit = Deposit.objects.create(user=receiver_user,
                                                                                     code=new_deposit_code,
                                                                                     amount=amount,
                                                                                     currency='pounds')
                                                    system_balance.save()
                                                    deposit.save()
                                                    return render(request, 'Eirmon_credit/transactions.html')
                                            else:
                                                print('amount entered is more than available balance or invalid')
                                        else:
                                            print('Insufficient funds in account')
                                    elif system_balance.currency == 'dollars' and currency == 'dollars':
                                        if system_balance.total > 0:
                                            if system_balance.total >= amount > 0:
                                                    system_balance.total = system_balance.total - amount
                                                    deposit = Deposit.objects.create(user=receiver_user,
                                                                                     code=new_deposit_code,
                                                                                     amount=amount,
                                                                                     currency='dollars')
                                                    system_balance.save()
                                                    deposit.save()
                                                    return render(request, 'Eirmon_credit/transactions.html')
                                            else:
                                                print('amount entered is more than available balance or invalid')
                                        else:
                                            print('Insufficient funds in account')
                                    else:
                                        context = {
                                            'error': 'System currency can not be verified',
                                        }
                                        return render(request, 'Eirmon_credit/topup.html', context)

                                else:
                                    print('User not agent')
                            except ObjectDoesNotExist:
                                print('user doesnt exist')
                        else:
                            context = {
                                'error':'Error transaction prohibited',
                            }
                            return  render(request, 'Eirmon_credit/topup.html', context)
                    else:
                        print('Code already exists1')

                else:
                    for x in range(deposit_code_length):
                        deposit_code += random.choice(characters)
                        new_deposit_code = deposit_code
                    new_deposit_code
                    try:
                        if system_balance and agent:
                            if system_balance.currency == 'pounds' and currency == 'pounds':
                                if system_balance.total > 0:
                                    if system_balance.total >= amount > 0:
                                        system_balance.total = system_balance.total - amount
                                        deposit = Deposit.objects.create(user=receiver_user,
                                                                         code=new_deposit_code,
                                                                         amount=amount, currency='pounds')
                                        system_balance.save()
                                        deposit.save()
                                        return render(request, 'Eirmon_credit/transactions.html')
                                    else:
                                        print('amount entered is more than available balance or invalid')
                                else:
                                    print('Insufficient funds in account')
                            elif system_balance.currency == 'dollars' and currency == 'dollars':
                                if system_balance.total > 0:
                                    if system_balance.total >= amount > 0:
                                        system_balance.total = system_balance.total - amount
                                        deposit = Deposit.objects.create(user=receiver_user,
                                                                         code=new_deposit_code,
                                                                         amount=amount, currency='dollars')
                                        system_balance.save()
                                        deposit.save()
                                        return render(request, 'Eirmon_credit/transactions.html')
                                    else:
                                        print('amount entered is more than available balance or invalid')
                                else:
                                    print('Insufficient funds in account')
                            else:
                                context = {
                                    'error': 'System currency can not be verified',
                                }
                                return render(request, 'Eirmon_credit/topup.html', context)
                        else:
                            print('User not agent')
                    except ObjectDoesNotExist:
                        print('user doesnt exist')
            except MultiValueDictKeyError:
                context = {
                    'error': DictKeyError,
                }
                return render(request, 'Eirmon_credit/topup.html', context)

        except ObjectDoesNotExist:
            context = {
                'error':'Incomplete Form Submission or Unknown username',
            }
            return render(request, 'Eirmon_credit/topup.html', context)
        except ValueError:
            context = {
                'error': 'Invalid Amount Entered',
            }
            return render(request, 'Eirmon_credit/topup.html', context)

# Withdrawing money from user account via Agent
@login_required
def AgentDebit(request):
    user = request.user
    if request.method == 'GET':
        try:
            agent = Agent.objects.get(user=user)
            if agent:
                context = {
                    'form': UserBalanceDebit,
                }
                return render(request, 'Eirmon_credit/agent_withdraw.html', context)
        except ObjectDoesNotExist:
            context = {
                'Forbiden': 'You are not authorized to access this resource',
            }
            return render(request, 'Eirmon_credit/forbiden.html', context)
    else:
        try:
            agent = Agent.objects.get(user=user)
            if agent:
                username = request.POST['username']
                try:
                    agent_user = str(user.username)
                    withdrawer_user = User.objects.get(username=username)
                    withdraw_code = request.POST['code']
                    if withdrawer_user:
                        if user.username != withdrawer_user.username:
                            try:
                                agent = Agent.objects.get(user=user)
                                withdrawer_balance = Balance.objects.get(user=withdrawer_user)
                                system_balance = SystemBalance.objects.get(agent=agent)
                                if system_balance and agent:
                                    withdraw = Withdraw.objects.get(code=withdraw_code, user=withdrawer_user)
                                    if withdraw.is_valid:
                                        user_is_restricted = RestrictedUser.objects.get(user=withdrawer_user)
                                        amount = withdraw.amount
                                        if system_balance.agent == agent and system_balance.currency == 'pounds':
                                            if system_balance.total >= amount > 0:
                                                if withdrawer_balance.balance >= amount:
                                                    system_balance.total = system_balance.total + amount
                                                    withdrawer_balance.balance = withdrawer_balance.balance - amount
                                                    system_balance.save()
                                                    withdrawer_balance.save()
                                                    withdraw.is_valid = False
                                                    withdraw.save()
                                                    user_is_restricted.is_able = True
                                                    user_is_restricted.save()
                                                    date = datetime.date.today()
                                                    transaction = Transaction.objects.create(description='Withdraw', date=date,amount=str(amount),user=withdrawer_user, receiver=agent_user)
                                                    transaction.save()
                                                    messages.success(request, 'Withdraw Successful.')
                                                    return render(request, 'Eirmon_credit/transactions.html')

                                                else:
                                                    print('amount entered is more than available balance or invalid')
                                            else:
                                                print('Insufficient funds in account')
                                        elif system_balance.agent == agent and system_balance.currency == 'dollars':
                                            if system_balance.total >= amount > 0:
                                                if withdrawer_balance.usd_balance >= amount:
                                                    system_balance.total = system_balance.total + amount
                                                    withdrawer_balance.usd_balance = withdrawer_balance.usd_balance - amount
                                                    system_balance.save()
                                                    withdrawer_balance.save()
                                                    withdraw.is_valid = False
                                                    withdraw.save()
                                                    user_is_restricted.is_able = True
                                                    user_is_restricted.save()
                                                    date = datetime.date.today()
                                                    transaction = Transaction.objects.create(description='Withdraw',
                                                                                             date=date,
                                                                                             amount=str(amount),
                                                                                             user=withdrawer_user,
                                                                                             receiver=agent_user)
                                                    transaction.save()
                                                    messages.success(request, 'Withdraw Successful.')
                                                    return render(request, 'Eirmon_credit/transactions.html')

                                                else:
                                                    print('amount entered is more than available balance or invalid')
                                            else:
                                                print('Insufficient funds in account')
                                        else:
                                            print('System Currency can not be verified wee')
                                    else:
                                        print('Invalid Code ')
                                else:
                                    print('User not agent')
                                    print(user)

                            except ObjectDoesNotExist:
                                print('user doesnt exist')
                        else:
                            print('Error transaction prohibited')
                    else:
                        print('No Matching User Found')
                except ObjectDoesNotExist:
                    print('No data entered')
        except ObjectDoesNotExist:
            context = {
                'Forbiden': 'You are not authorized to access this resource',
            }
            return render(request, 'Eirmon_credit/forbiden.html', context)

# User Deposit and validation
@login_required
def User_Deposit(request):
    if request.method == 'GET':
        context = {
            'form': DepositForm()
        }
        return render(request, 'Eirmon_credit/user_deposit.html', context)
    else:
        user = request.user
        username = user.username
        code = request.POST['code']

        try:
            deposit = Deposit.objects.get(user=user, code=code, is_valid=True)
            if deposit:
                user_balance = Balance.objects.get(user=user)
                if deposit.currency == 'pounds':
                    if deposit.amount > 0:
                        user_balance.balance = user_balance.balance + int(deposit.amount)
                        user_balance.save()
                        deposit.is_valid = False
                        deposit.save()
                        # deposit.delete()
                        date = datetime.date.today()
                        transaction = Transaction.objects.create(description='Deposit', date=date, amount=str(deposit.amount),user=request.user, receiver=username)
                        transaction.save()
                        messages.success(request, 'Deposit Successful.')
                        return redirect('Eirmon_root:Eirmon_root_dashboardpage')
                    else:
                        print('Invalid amount Entered')
                elif deposit.currency == 'dollars':
                    if deposit.amount > 0:
                        user_balance.usd_balance = user_balance.usd_balance + int(deposit.amount)
                        user_balance.save()
                        deposit.is_valid = False
                        deposit.save()
                        # deposit.delete()
                        date = datetime.date.today()
                        transaction = Transaction.objects.create(description='Deposit', date=date, amount=str(deposit.amount),user=request.user, receiver=username)
                        transaction.save()
                        messages.success(request, 'Deposit Successful.')
                        return redirect('Eirmon_root:Eirmon_root_dashboardpage')
                    else:
                        print('Invalid amount Entered')
                else:
                    'Deposit currency could not be verified'
            else:
                print('Invalid Code')
        except ObjectDoesNotExist:
            context = {
                'error':"User deposit doesn't exist Or is invalid.",
            }
            return render(request, 'Eirmon_credit/user_deposit.html', context)

# User Withdraw request and withdraw code creation
@login_required
def User_withdraw(request):
    user = request.user
    if request.method == 'GET':
        context = {
            'form': WithdrawForm
        }
        return render(request, 'Eirmon_credit/withdraw.html', context)
    else:
        DictKeyError = 'Invalid currency'
        try:
            amount = int(request.POST['amount'])
            withdraw_code_length = len(str(amount))
            if withdraw_code_length == 1:
                withdraw_code_length += 4
            elif withdraw_code_length > 5:
                withdraw_code_length = 5
            elif withdraw_code_length == 2:
                withdraw_code_length += 3
            elif withdraw_code_length == 3:
                withdraw_code_length += 2
            elif withdraw_code_length == 4:
                withdraw_code_length += 1
            else:
                withdraw_code_length = 5
            withdraw_code_length
            characters = list('abc123defg456hijkl789mnopqrstuvwxyz')
            withdrawcodelist = []
            withdraw_code = ''
            try:
                if request.POST.get('checkbox'):
                    error = 'Missing fields detected'
                    user_is_restricted = RestrictedUser.objects.get(user=user)
                    if user_is_restricted.is_able:
                        try:
                            user_balance = Balance.objects.get(user=user)
                            currency = request.POST['currency']
                            withdraws = Withdraw.objects.all()
                            if withdraws:
                                for withdraw in withdraws:
                                    withdrawcodelist.append(withdraw.code)
                                    newwithdrawlist = withdrawcodelist
                                newwithdrawlist
                                for x in range(withdraw_code_length):
                                    withdraw_code += random.choice(characters)
                                withdraw_code
                                if withdraw_code not in newwithdrawlist:
                                    new_withdraw_code = withdraw_code
                                    if amount and currency:
                                        try:
                                            if currency == 'pounds' and amount > 0:
                                                if user_balance.balance >= amount:
                                                        withdraw = Withdraw.objects.create(user=user, code=new_withdraw_code,amount=amount, currency='pounds')
                                                        withdraw.save()
                                                        user_is_restricted.is_able = False
                                                        user_is_restricted.save()
                                                else:
                                                    context = {
                                                        'error': 'Insufficient funds in Account'
                                                    }
                                                    return render(request, 'Eirmon_credit/withdraw.html', context)
                                            elif currency == 'dollars'  and amount > 0:
                                                if user_balance.usd_balance >= amount:
                                                        withdraw = Withdraw.objects.create(user=user, code=new_withdraw_code,
                                                                                           amount=amount, currency='dollars')
                                                        withdraw.save()
                                                        user_is_restricted.is_able = False
                                                        user_is_restricted.save()
                                                else:
                                                    context = {
                                                        'error': 'Insufficient funds in Account'
                                                    }
                                                    return render(request, 'Eirmon_credit/withdraw.html', context)
                                            else:
                                                print('Amount Entered is invalid or Currency can not be verified')
                                        except error as e:
                                            context = {
                                                'error': e
                                            }
                                            return render(request, 'Eirmon_credit/withdraw.html', context)
                                    else:
                                        print('Both currency and amount must be selected')
                                else:
                                    print('Code already exists1')

                            else:
                                if amount and currency:
                                    for x in range(withdraw_code_length):
                                        withdraw_code += random.choice(characters)
                                        new_withdraw_code = withdraw_code
                                    new_withdraw_code
                                    try:
                                        if currency == 'pounds' and amount > 0:
                                            if user_balance.balance >= amount:
                                                withdraw = Withdraw.objects.create(user=user, code=new_withdraw_code,amount=amount, currency='pounds')
                                                withdraw.save()
                                                user_is_restricted.is_able = False
                                                user_is_restricted.save()
                                            else:
                                                context = {
                                                    'error': 'Insufficient funds in Account'
                                                }
                                                return render(request, 'Eirmon_credit/withdraw.html', context)
                                        elif currency == 'dollars'  and amount > 0:
                                            if user_balance.usd_balance >= amount:
                                                withdraw = Withdraw.objects.create(user=user, code=new_withdraw_code,
                                                                                   amount=amount, currency='dollars')
                                                withdraw.save()
                                                user_is_restricted.is_able = False
                                                user_is_restricted.save()
                                            else:
                                                context = {
                                                    'error': 'Insufficient funds in Account'
                                                }
                                                return render(request, 'Eirmon_credit/withdraw.html', context)
                                        else:
                                            print('Amount Entered is invalid or Currency can not be verified')
                                    except error as e:
                                        context = {
                                            'error': e
                                        }
                                        return render(request, 'Eirmon_credit/withdraw.html', context)
                                else:
                                    print('Both currency and amount must be selected')
                        except:
                            context = {
                                'error': error
                            }
                            return render(request, 'Eirmon_credit/withdraw.html', context)
                    else:
                        print('Action Restricted')
                else:
                    context = {
                        'error_check': 'You must agree our terms and conditions'
                    }
                    return render(request, 'Eirmon_credit/withdraw.html', context)
            except MultiValueDictKeyError:
                context = {
                    'error': DictKeyError,
                }
                return render(request, 'Eirmon_credit/topup.html', context)

        except ObjectDoesNotExist:
            context = {
                'error':'Incomplete Form Submission or Unknown username',
            }
            return render(request, 'Eirmon_credit/withdraw.html', context)
        except ValueError:
            context = {
                'error': 'Invalid Amount Entered',
            }
            return render(request, 'Eirmon_credit/withdraw.html', context)


