from django.contrib import admin
from django.urls import path
# On importe le fichier views en entier pour pouvoir utiliser "views.quelquechose"
from authentication import views 
from django.contrib.auth import views as auth_views # Pour le logout intégré

urlpatterns = [
    path('admin/', admin.site.urls),
    # Ici on utilise la classe importée via le fichier views
    path('login/', views.CustomLoginView.as_view(), name='login'),
    # Ici on utilise la fonction register du fichier views
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'), # Notre nouvelle page
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]