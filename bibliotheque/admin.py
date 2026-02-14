from django.contrib import admin
from .models import Auteur, Livre, Emprunt

@admin.register(Auteur)
class AuteurAdmin(admin.ModelAdmin):
    list_display = ('id', 'nom')
    search_fields = ('nom',)

@admin.register(Livre)
class LivreAdmin(admin.ModelAdmin):
    list_display = ('id', 'titre', 'auteur', 'isbn', 'est_disponible')
    list_filter = ('auteur',)
    search_fields = ('titre', 'isbn')

@admin.register(Emprunt)
class EmpruntAdmin(admin.ModelAdmin):
    list_display = ('id', 'livre', 'date_emprunt', 'date_retour')
    list_filter = ('date_emprunt', 'date_retour')
    date_hierarchy = 'date_emprunt'