from django import forms


class UserBalanceTopUpForm(forms.Form):
    username = forms.CharField(label='Username', max_length=100)
    amount = forms.IntegerField()

class UserBalanceDebit(forms.Form):
    username = forms.CharField(label='Username', max_length=100)
    code = forms.CharField(label='Code', max_length=200)

class DepositForm(forms.Form):
    code = forms.CharField(label='Code', max_length=200)

class WithdrawForm(forms.Form):
    username = forms.CharField(label='Username', max_length=100)
    amount = forms.IntegerField()