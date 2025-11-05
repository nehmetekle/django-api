from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.PositiveBigIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    # this is constructor to return name of product when we call it
    def __str__(self): # __str__ method is used to define a human-readable representation of the object
        return self.name
    

class Car(models.Model):
    brand = models.CharField(default='x', max_length=25)
    model = models.CharField(default='x', max_length=25)
    year = models.PositiveIntegerField()
    
    def __str__(self):
        return self.brand
