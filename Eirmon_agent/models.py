from django.db import models
from Eirmon_credit.models import Balance
from django.contrib.auth.models import User
from django.db.models.signals import post_save

class RestrictedUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_able = models.BooleanField(default=True)

    def __str__(self):
        return self.user.username

def post_save_settings_model_receiver(sender, instance, created, *args, **kwargs):
    if created:
        try:
            RestrictedUser.objects.create(user=instance)
        except:
            print('Error')

post_save.connect(post_save_settings_model_receiver, sender=User)
