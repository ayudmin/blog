from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from Eirmon_auth.models import Agent

class Balance(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    balance = models.IntegerField(default=0)
    usd_balance = models.IntegerField(default=0)
    user_points = models.IntegerField(default=0)

    def __str__(self):
        return self.user.username

def post_save_settings_model_receiver(sender, instance, created, *args, **kwargs):
    if created:
        try:
            Balance.objects.create(user=instance)
        except:
            print('Error')

post_save.connect(post_save_settings_model_receiver, sender=User)

class SystemBalance(models.Model):
    STATUS_CHOICES = (
        ('pounds', 'pounds'),
        ('dollars', 'dollars'),
    )
    name = models.CharField(max_length=100)
    total = models.IntegerField(default=0)
    agent = models.OneToOneField(Agent, on_delete=models.CASCADE)
    currency = models.CharField(max_length=50, choices=STATUS_CHOICES)

    def __str__(self):
        return self.agent.user.username

class Point(models.Model):
    name = models.CharField(max_length=100)
    total = models.IntegerField(default=0)

    def __str__(self):
        return self.name

class Transaction(models.Model):
    description = models.CharField(max_length=100)
    date = models.DateField()
    amount = models.CharField(max_length=2080)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    receiver = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username

class Deposit(models.Model):
    STATUS_CHOICES = (
        ('pounds', 'pounds'),
        ('dollars', 'dollars'),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=100)
    amount = models.IntegerField()
    is_valid = models.BooleanField(default=True)
    currency = models.CharField(max_length=50, choices=STATUS_CHOICES)

    def __str__(self):
        return self.code

class Withdraw(models.Model):
    STATUS_CHOICES = (
        ('pounds', 'pounds'),
        ('dollars', 'dollars'),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=100)
    amount = models.IntegerField()
    is_valid = models.BooleanField(default=True)
    currency = models.CharField(max_length=50, choices=STATUS_CHOICES)

    def __str__(self):
        return self.code

