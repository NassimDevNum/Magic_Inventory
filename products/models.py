from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self): return self.name

class Product(models.Model):
    SIZE_CHOICES = [
        ('S', 'Small'), ('M', 'Medium'), ('L', 'Large'), ('XL', 'Extra Large'),
        ('OS', 'One Size'), ('PETIT', 'Le Petit'), ('MICRO', 'Micro'), ('BIG', 'Big'),
    ]

    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    photo_front = models.ImageField(upload_to='products/front/', null=True, blank=True)
    photo_back = models.ImageField(upload_to='products/back/', null=True, blank=True)
    production_price = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    fabric = models.CharField(max_length=200)
    size = models.CharField(max_length=10, choices=SIZE_CHOICES)
    quantity = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.name} ({self.size})"