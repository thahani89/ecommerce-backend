from django.db import models

class Product(models.Model):
    ProductID = models.IntegerField(unique=True)
    ProductCode = models.CharField(max_length=100)
    ProductName = models.CharField(max_length=255)
    SalesPrice = models.IntegerField(default=0)
    PurchasePrice = models.IntegerField(default=0)
    

    def __str__(self):
        return self.ProductName