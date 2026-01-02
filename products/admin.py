from django.contrib import admin
from .models import Category, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # On choisit les colonnes à afficher dans la liste
    list_display = ('name', 'category', 'size', 'quantity', 'selling_price', 'fabric')
    # On ajoute des filtres sur le côté pour naviguer facilement
    list_filter = ('category', 'size', 'fabric')
    # On ajoute une barre de recherche
    search_fields = ('name', 'fabric')