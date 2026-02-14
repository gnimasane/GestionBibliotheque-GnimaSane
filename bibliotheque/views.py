from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Count, Q
from .models import Auteur, Livre, Emprunt
from .forms import AuteurForm, LivreForm, EmpruntForm


# ========== PAGE D'ACCUEIL (DASHBOARD) ==========
def dashboard(request):
    # Nombre total de livres
    total_livres = Livre.objects.count()

    # Nombre de livres disponibles (pas empruntés ou retournés)
    livres_empruntes = Emprunt.objects.filter(date_retour__isnull=True).values_list('livre_id', flat=True)
    livres_disponibles = Livre.objects.exclude(id__in=livres_empruntes).count()

    # Auteur avec le plus de livres
    auteur_top = Auteur.objects.annotate(
        nb_livres=Count('livres')
    ).order_by('-nb_livres').first()

    context = {
        'total_livres': total_livres,
        'livres_disponibles': livres_disponibles,
        'auteur_top': auteur_top,
    }
    return render(request, 'bibliotheque/dashboard.html', context)


# ========== VUES AUTEURS ==========
def liste_auteurs(request):
    auteurs = Auteur.objects.annotate(nb_livres=Count('livres')).order_by('id')
    return render(request, 'bibliotheque/auteurs/liste.html', {'auteurs': auteurs})


def ajouter_auteur(request):
    if request.method == 'POST':
        form = AuteurForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Auteur ajouté avec succès !')
            return redirect('liste_auteurs')
    else:
        form = AuteurForm()
    return render(request, 'bibliotheque/auteurs/form.html', {'form': form, 'action': 'Ajouter'})


def modifier_auteur(request, id):
    auteur = get_object_or_404(Auteur, id=id)
    if request.method == 'POST':
        form = AuteurForm(request.POST, instance=auteur)
        if form.is_valid():
            form.save()
            messages.success(request, 'Auteur modifié avec succès !')
            return redirect('liste_auteurs')
    else:
        form = AuteurForm(instance=auteur)
    return render(request, 'bibliotheque/auteurs/form.html', {'form': form, 'action': 'Modifier'})


def supprimer_auteur(request, id):
    auteur = get_object_or_404(Auteur, id=id)
    if request.method == 'POST':
        auteur.delete()
        messages.success(request, 'Auteur supprimé avec succès !')
        return redirect('liste_auteurs')
    return render(request, 'bibliotheque/auteurs/confirmer_suppression.html', {'auteur': auteur})


# ========== VUES LIVRES ==========
def liste_livres(request):
    livres_list = Livre.objects.select_related('auteur').order_by('id')

    # Pagination
    paginator = Paginator(livres_list, 5)
    page_number = request.GET.get('page')
    livres = paginator.get_page(page_number)

    return render(request, 'bibliotheque/livres/liste.html', {'livres': livres})


def ajouter_livre(request):
    if request.method == 'POST':
        form = LivreForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livre ajouté avec succès !')
            return redirect('liste_livres')
    else:
        form = LivreForm()
    return render(request, 'bibliotheque/livres/form.html', {'form': form, 'action': 'Ajouter'})


def modifier_livre(request, id):
    livre = get_object_or_404(Livre, id=id)
    if request.method == 'POST':
        form = LivreForm(request.POST, instance=livre)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livre modifié avec succès !')
            return redirect('liste_livres')
    else:
        form = LivreForm(instance=livre)
    return render(request, 'bibliotheque/livres/form.html', {'form': form, 'action': 'Modifier'})


def supprimer_livre(request, id):
    livre = get_object_or_404(Livre, id=id)
    if request.method == 'POST':
        livre.delete()
        messages.success(request, 'Livre supprimé avec succès !')
        return redirect('liste_livres')
    return render(request, 'bibliotheque/livres/confirmer_suppression.html', {'livre': livre})


# ========== VUES EMPRUNTS ==========
def liste_emprunts(request):
    emprunts_list = Emprunt.objects.select_related('livre__auteur').order_by('-date_emprunt')

    # Pagination
    paginator = Paginator(emprunts_list, 5)
    page_number = request.GET.get('page')
    emprunts = paginator.get_page(page_number)

    return render(request, 'bibliotheque/emprunts/liste.html', {'emprunts': emprunts})


def ajouter_emprunt(request):
    if request.method == 'POST':
        form = EmpruntForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Emprunt ajouté avec succès !')
            return redirect('liste_emprunts')
    else:
        form = EmpruntForm()
    return render(request, 'bibliotheque/emprunts/form.html', {'form': form, 'action': 'Ajouter'})


def modifier_emprunt(request, id):
    emprunt = get_object_or_404(Emprunt, id=id)
    if request.method == 'POST':
        form = EmpruntForm(request.POST, instance=emprunt)
        if form.is_valid():
            form.save()
            messages.success(request, 'Emprunt modifié avec succès !')
            return redirect('liste_emprunts')
    else:
        form = EmpruntForm(instance=emprunt)
    return render(request, 'bibliotheque/emprunts/form.html', {'form': form, 'action': 'Modifier'})


def supprimer_emprunt(request, id):
    emprunt = get_object_or_404(Emprunt, id=id)
    if request.method == 'POST':
        emprunt.delete()
        messages.success(request, 'Emprunt supprimé avec succès !')
        return redirect('liste_emprunts')
    return render(request, 'bibliotheque/emprunts/confirmer_suppression.html', {'emprunt': emprunt})