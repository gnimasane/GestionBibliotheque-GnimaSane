from django import forms
from .models import Auteur, Livre, Emprunt

# Formulaire Auteur
class AuteurForm(forms.ModelForm):
    class Meta:
        model = Auteur
        fields = ['nom']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de l\'auteur'}),
        }

# Formulaire Livre
class LivreForm(forms.ModelForm):
    class Meta:
        model = Livre
        fields = ['titre', 'auteur', 'isbn']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre du livre'}),
            'auteur': forms.Select(attrs={'class': 'form-control'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ISBN (13 chiffres)'}),
        }

# Formulaire Emprunt
class EmpruntForm(forms.ModelForm):
    class Meta:
        model = Emprunt
        fields = ['livre', 'date_emprunt', 'date_retour']
        widgets = {
            'livre': forms.Select(attrs={'class': 'form-control'}),
            'date_emprunt': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'date_retour': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }