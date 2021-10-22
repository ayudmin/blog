from django.db import models



class Product(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='Eirmon_shop/images', blank=True)
    description = models.CharField(max_length=255)
    price = models.IntegerField(default=0)
    points = models.IntegerField(default=0)

    def __str__(self):
        return self.name




