from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # URLs Auteurs
    path('auteurs/', views.liste_auteurs, name='liste_auteurs'),
    path('auteurs/ajouter/', views.ajouter_auteur, name='ajouter_auteur'),
    path('auteurs/modifier/<int:id>/', views.modifier_auteur, name='modifier_auteur'),
    path('auteurs/supprimer/<int:id>/', views.supprimer_auteur, name='supprimer_auteur'),

    # URLs Livres
    path('livres/', views.liste_livres, name='liste_livres'),
    path('livres/ajouter/', views.ajouter_livre, name='ajouter_livre'),
    path('livres/modifier/<int:id>/', views.modifier_livre, name='modifier_livre'),
    path('livres/supprimer/<int:id>/', views.supprimer_livre, name='supprimer_livre'),

    # URLs Emprunts
    path('emprunts/', views.liste_emprunts, name='liste_emprunts'),
    path('emprunts/ajouter/', views.ajouter_emprunt, name='ajouter_emprunt'),
    path('emprunts/modifier/<int:id>/', views.modifier_emprunt, name='modifier_emprunt'),
    path('emprunts/supprimer/<int:id>/', views.supprimer_emprunt, name='supprimer_emprunt'),
]