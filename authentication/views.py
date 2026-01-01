from django.shortcuts import render

# Create your views here.
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required

from django.shortcuts import render, redirect
from .forms import RegisterForm

class CustomLoginView(LoginView):
    template_name = 'authentication/login.html' # PAS de "/" au début


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login') # Redirige vers le login après succès
    else:
        form = RegisterForm()
    return render(request, 'authentication/register.html', {'form': form})



@login_required # Seuls les gens connectés peuvent voir ça
def dashboard(request):
    return render(request, 'authentication/dashboard.html')