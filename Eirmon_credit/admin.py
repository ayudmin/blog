from django.contrib import admin
from .models import Balance, Point, SystemBalance, Transaction, Deposit, Withdraw

admin.site.register(Balance)
admin.site.register(SystemBalance)
admin.site.register(Point)
admin.site.register(Transaction)
admin.site.register(Deposit)
admin.site.register(Withdraw)


