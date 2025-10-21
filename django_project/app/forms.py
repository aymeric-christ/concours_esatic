from django import forms
from .models import Inscription

class InscriptionForm(forms.ModelForm):
    class Meta:
        model = Inscription
        fields = ['nom', 'prenom', 'email', 'niveau_etude', 'concours', 'etablissement_precedent']

class LoginForm(forms.Form):
    code_unique = forms.CharField(max_length=20, label="Code Unique")
