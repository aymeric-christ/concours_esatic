from django.contrib import admin
from django.urls import path , include
from . import views
urlpatterns = [
    path('',views.ajouter_etudiant,name='ajouter_etudiant'),
    path('bienvenue/<int:id>/', views.bienvenue, name='bienvenue')
]
