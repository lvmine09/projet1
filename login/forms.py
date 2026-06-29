from django import forms
from etudiant.models import User
from professeur.models import Professeur
from administrateur.models import Admin

class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Entrez votre email',
            'required': True
        }),
        label='Email'
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Entrez votre mot de passe',
            'required': True
        }),
        label='Mot de passe'
    )
    role = forms.ChoiceField(
        choices=[
            ('etudiant', 'Étudiant'),
            ('professeur', 'Professeur'),
            ('admin', 'Administrateur')
        ],
        widget=forms.Select(attrs={
            'class': 'form-control'
        }),
        label='Rôle'
    )
