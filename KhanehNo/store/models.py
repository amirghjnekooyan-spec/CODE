from django.db import models



class Product(models.Model):
    
    name = models.CharField(max_length=200)
    
    
    description = models.TextField()
    
    price = models.PositiveIntegerField()
    
    category = models.CharField(max_length=100)
    
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name
    