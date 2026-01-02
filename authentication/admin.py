from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

# On enregistre le modèle pour qu'il apparaisse dans l'interface
admin.site.register(CustomUser, UserAdmin)