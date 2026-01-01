from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    # Ajoute ici tes champs personnalisés
    role = models.CharField(max_length=20, choices=[
        ('admin', 'Administrateur'),
        ('staff', 'Personnel')
    ], default='staff')
    
    def __str__(self):
        return self.username