from django.shortcuts import render
from .models import Product

def inventory_view(request):
    # On récupère tous les produits de la base de données
    products = Product.objects.all()
    # On les envoie à la page HTML
    return render(request, 'products/inventory.html', {'products': products})