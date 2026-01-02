from django.contrib import admin
from django.urls import path
from authentication import views 
from django.contrib.auth import views as auth_views
from django.conf import settings # Import important pour les photos
from django.conf.urls.static import static # Import important pour les photos
from products import views as product_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('inventory/', product_views.inventory_view, name='inventory'),
]

# Cette partie permet à Django de servir les images (Front/Back) pendant le développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)