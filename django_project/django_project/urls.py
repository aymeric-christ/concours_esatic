from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inscription_view, name='inscription'),
    path('login/', views.login_view, name='login'),
    path('bienvenue/<int:pk>/', views.bienvenue_view, name='bienvenue'),
    path('telecharger/<int:pk>/', views.telecharger_recu, name='telecharger_recu'),
]
