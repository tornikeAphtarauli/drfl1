from django.db import models
from products.models import Products
from django.core.validators import MinValueValidator,MaxValueValidator
from django.conf import settings


class Basket(models.Model):
    #owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    quantity = models.IntegerField(validators=[MinValueValidator(1),MaxValueValidator(1000)])
    price = models.DecimalField(max_digits=5,decimal_places=2,validators=[MinValueValidator(1),MaxValueValidator(1000)])
    #products = models.ManyToManyField(Products,related_name='baskets')
    products = models.ForeignKey(Products,related_name='baskets',on_delete=models.CASCADE)

    

