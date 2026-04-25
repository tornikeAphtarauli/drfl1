from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField()

    def __str__(self):
        return f"{self.id}-{self.name}"

class Products(models.Model):
    name = models.CharField()
    price = models.DecimalField(max_digits=5,decimal_places=2)
    nuts = models.BooleanField(default=False)
    image = models.URLField()
    vegeterian = models.BooleanField(default=False)
    spiciness = models.IntegerField()
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name="products")

