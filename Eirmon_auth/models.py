from django.db import models
from django.db.models.signals import post_save
from django.contrib.auth.models import User
import uuid




class UserProfile(models.Model):
    STATUS_CHOICES = (
        ('male', 'male'),
        ('female', 'female'),
        ('past_due', 'past_due'),
        ('trialing', 'trialing'),
    )
    phone = models.CharField(max_length=20, null=True, default=None, blank=True)
    born_date = models.DateField(null=True,  default=None, blank=True)
    email = models.EmailField(max_length=254)
    user = models.OneToOneField(User,on_delete=models.CASCADE, primary_key=True,)

    def __str__(self):
        return self.user.username


def post_user_created_signal(sender, instance, created, **kwargs):
    if created:
        try:
            UserProfile.objects.create(user=instance)
        except:
            print('Error')

post_save.connect(post_user_created_signal, sender=User)

class EirmonMembership(models.Model):
    STATUS_CHOICES = (
        ('active', 'active'),
        ('canceled', 'canceled'),
        ('past_due', 'past_due'),
        ('trialing', 'trialing'),
    )
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    user_sub_id = models.UUIDField(max_length=255, default = uuid.uuid4)
    plan = models.ForeignKey('Plan', on_delete=models.CASCADE)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='trailing')
    def is_active(self):
        return self.status == 'trailing' or self.status == 'active'
    def __str__(self):
        return self.user.username

class Plan(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    description = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Agent(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username

