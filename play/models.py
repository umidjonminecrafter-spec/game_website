

from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    bio = models.TextField()
    img = models.ImageField()
    joylash = models.CharField(max_length=100,choices=(('caro','caruselga'), ('pro','productga')))

    def __str__(self):
        return self.name



class Falrew(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    bio = models.TextField()
    img = models.ImageField()
    joylash = models.CharField(max_length=100,choices=(('sara','saraga'), ('wet','wetga')))

    def __str__(self):
        return self.name