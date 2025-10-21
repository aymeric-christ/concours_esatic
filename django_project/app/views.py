from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from .models import Inscription
from .forms import InscriptionForm, LoginForm
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
import barcode
from barcode.writer import ImageWriter
import io
import os

def inscription_view(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            inscription = form.save()
            return redirect('bienvenue', pk=inscription.pk)
    else:
        form = InscriptionForm()
    return render(request, 'app/inscription.html', {'form': form})

def bienvenue_view(request, pk):
    inscription = get_object_or_404(Inscription, pk=pk)
    return render(request, 'app/bienvenue.html', {'inscription': inscription})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            code_unique = form.cleaned_data['code_unique']
            try:
                inscription = Inscription.objects.get(code_unique=code_unique.upper())
                return redirect('bienvenue', pk=inscription.pk)
            except Inscription.DoesNotExist:
                messages.error(request, 'Code unique invalide.')
    else:
        form = LoginForm()
    return render(request, 'app/login.html', {'form': form})

def telecharger_recu(request, pk):
    inscription = get_object_or_404(Inscription, pk=pk)
    
    # Générer le code-barre
    code128 = barcode.get('code128', inscription.code_unique, writer=ImageWriter())
    buffer = io.BytesIO()
    code128.write(buffer)
    buffer.seek(0)
    barcode_image = ImageReader(buffer)
    
    # Créer le PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="recu_{inscription.code_unique}.pdf"'
    
    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter
    
    # Titre
    p.setFont("Helvetica-Bold", 16)
    p.drawString(100, height - 50, "Reçu d'Inscription au Concours")
    
    # Infos clés
    p.setFont("Helvetica", 12)
    y = height - 100
    p.drawString(100, y, f"Nom: {inscription.nom}")
    y -= 20
    p.drawString(100, y, f"Prénom: {inscription.prenom}")
    y -= 20
    p.drawString(100, y, f"Email: {inscription.email}")
    y -= 20
    p.drawString(100, y, f"Niveau d'étude: {inscription.get_niveau_etude_display()}")
    y -= 20
    p.drawString(100, y, f"Concours souhaité: {inscription.get_concours_display()}")
    y -= 20
    p.drawString(100, y, f"Établissement précédent: {inscription.etablissement_precedent}")
    y -= 20
    p.drawString(100, y, f"Date d'inscription: {inscription.date_inscription.strftime('%d/%m/%Y %H:%M')}")
    
    # Code-barre
    p.drawImage(barcode_image, 100, y - 100, width=200, height=50)
    p.drawString(100, y - 120, f"Code unique: {inscription.code_unique}")
    
    p.showPage()
    p.save()
    
    return response
