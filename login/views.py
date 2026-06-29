from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
from etudiant.models import User
from professeur.models import Professeur
from administrateur.models import Admin
from .forms import LoginForm

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            role = form.cleaned_data['role']
            
            # Authentifier selon le rôle
            if role == 'etudiant':
                try:
                    user = User.objects.get(email=email, password=password)
                    request.session['user_id'] = user.id
                    request.session['user_name'] = user.name
                    request.session['role'] = 'etudiant'
                    return redirect('/')
                except User.DoesNotExist:
                    messages.error(request, 'Email ou mot de passe incorrect (Étudiant)')
            
            elif role == 'professeur':
                try:
                    prof = Professeur.objects.get(email=email, password=password)
                    request.session['prof_id'] = prof.id
                    request.session['prof_name'] = prof.name
                    request.session['role'] = 'professeur'
                    return redirect('/professeur/')
                except Professeur.DoesNotExist:
                    messages.error(request, 'Email ou mot de passe incorrect (Professeur)')
            
            elif role == 'admin':
                try:
                    admin = Admin.objects.get(email=email, password=password)
                    request.session['admin_id'] = admin.id
                    request.session['admin_name'] = admin.name
                    request.session['role'] = 'admin'
                    return redirect('/administrateur/')
                except Admin.DoesNotExist:
                    messages.error(request, 'Email ou mot de passe incorrect (Admin)')
    else:
        form = LoginForm()
    
    return render(request, 'login/login.html', {'form': form})

def logout_view(request):
    request.session.flush()
    messages.success(request, 'Déconnexion réussie')
    return redirect('/login/')
