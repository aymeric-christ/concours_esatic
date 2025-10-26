from django.shortcuts import render, redirect, get_object_or_404
from .forms import EtudiantForm
from .models import Etudiant

def ajouter_etudiant(request):
    if request.method == 'POST':
        form = EtudiantForm(request.POST)
        if form.is_valid():
            etudiant = form.save()
            return redirect('bienvenue', id=etudiant.id)  # passer l'ID
    else:
        form = EtudiantForm()
    return render(request, 'concours/formulaire.html', {'form': form})

def bienvenue(request, id):
    etudiant = get_object_or_404(Etudiant, id=id)
    return render(request, 'concours/bienvenue.html', {'etudiant': etudiant})
