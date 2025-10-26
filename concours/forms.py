from django import forms
from .models import Etudiant

class EtudiantForm(forms.ModelForm):
    class Meta:
        model = Etudiant
        fields = ['nom', 'prenom', 'concours_souhaite', 'email', 'password']
        widgets = {
            'nom': forms.TextInput(attrs={
                'placeholder': 'Nom',
                'class': 'input input-bordered w-100 mx-auto block font-bold',
            }),
            'prenom': forms.TextInput(attrs={
                'placeholder': 'Prénoms',
                'class': 'input input-bordered w-100 mx-auto block font-bold',
            }),
            'concours_souhaite': forms.TextInput(attrs={
                'placeholder': 'Concours souhaité',
                'class': 'input input-bordered w-100 mx-auto block font-bold',
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Email',
                'class': 'input input-bordered w-100 mx-auto block font-bold',
            }),
            'password': forms.PasswordInput(attrs={
                'placeholder': 'Mot de passe',
                'class': 'input input-bordered w-100 mx-auto block font-bold',
            }),
        }
