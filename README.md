 Gestion de Bibliothèque - Application Django

PRENOM ET  : GNIMA SANE
Date : Février 2026
Cours : Développement Web avec Django

 Table des matières
1. Description du projet
2. Fonctionnalités
3. Technologies utilisées
4. Structure du projet
5. Installation
6. Utilisation
7. Modèles de données
8. Questions répondues
9. Auteur

---
## Description du projet

Cette application web développée avec Django permet de gérer efficacement une bibliothèque. Elle offre des fonctionnalités complètes de gestion des auteurs, des livres et des emprunts, avec une interface utilisateur moderne et intuitive basée sur Bootstrap.
Le projet a été réalisé dans le cadre d'un travail pratique visant à mettre en œuvre les concepts fondamentaux de Django : modèles, vues, templates, formulaires, opérations CRUD et pagination.
## Fonctionnalités
Gestion des Auteurs
- Ajout d'un nouvel auteur
- Affichage de la liste complète des auteurs
- Modification des informations d'un auteur
- Suppression d'un auteur avec confirmation
- Comptage automatique du nombre de livres par auteur

Gestion des Livres
- Ajout d'un nouveau livre avec association à un auteur
- Affichage de la liste des livres avec pagination (5 livres par page)
- Modification des informations d'un livre
- Suppression d'un livre avec confirmation
- Affichage du statut de disponibilité

Gestion des Emprunts
- Enregistrement d'un nouvel emprunt
- Affichage de la liste des emprunts avec pagination (5 emprunts par page)
- Modification d'un emprunt pour enregistrer le retour
- Suppression d'un emprunt
- Suivi de l'état des emprunts

Tableau de bord
- Affichage du nombre total de livres
- Calcul et affichage du nombre de livres disponibles
- Identification de l'auteur ayant publié le plus de livres
- Interface visuelle avec statistiques en temps réel

## Technologies utilisées

Technologie - Version - Utilisation

Python - 3.14.2 - Langage de programmation
Django - 6.0.2 - Framework web backend
SQLite3 - Base de données
Bootstrap - 5.3.0 - Framework CSS pour l'interface
HTML5/CSS3 - Structure et style des pages
## Structure du projet

GestionBibliotheque/
    config/
        settings.py - Configuration Django
        urls.py - Routes principales
        wsgi.py - Configuration WSGI
    bibliotheque/
        migrations/ - Migrations de base de données
        templates/ - Templates HTML
            bibliotheque/
                base.html
                dashboard.html
                auteurs/
                livres/
                emprunts/
        admin.py - Configuration interface admin
        forms.py - Formulaires Django
        models.py - Modèles de données
        urls.py - Routes de l'application
        views.py - Vues et logique métier
    venv/ - Environnement virtuel
    manage.py - Script de gestion Django
    requirements.txt - Dépendances Python
    .gitignore - Fichiers à ignorer par Git
    README.md - Documentation du projet
## Installation

Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)
- Git

Étapes d'installation

1. Cloner le dépôt
git clone https://github.com/VotreUsername/GestionBibliotheque-GNIMA-SANE.git
cd GestionBibliotheque-GNIMA-SANE
2. Créer un environnement virtuel
python -m venv venv
3. Activer l'environnement virtuel
Sur Windows (PowerShell) :
venv\Scripts\Activate
Sur Windows (CMD) :
venv\Scripts\activate.bat
Sur macOS/Linux :
source venv/bin/activate
4. Installer les dépendances
pip install -r requirements.txt
5. Appliquer les migrations
python manage.py migrate
6. Créer un super utilisateur
python manage.py createsuperuser
Suivez les instructions pour créer un compte administrateur.

7. Lancer le serveur de développement
python manage.py runserver
8. Accéder à l'application
Ouvrez votre navigateur et accédez à :
- Application principale : http://127.0.0.1:8000/
- Interface d'administration : http://127.0.0.1:8000/admin/
- 
## Utilisation

Interface d'administration

L'interface d'administration Django permet de gérer facilement les données :

1. Accédez à http://127.0.0.1:8000/admin/
2. Connectez-vous avec les identifiants du super utilisateur
3. Vous pouvez ajouter, modifier et supprimer des auteurs, livres et emprunts

Interface utilisateur

L'interface publique est accessible via le menu de navigation :

- Accueil : Tableau de bord avec statistiques
- Livres : Gestion complète des livres avec pagination
- Auteurs : Gestion des auteurs
- Emprunts : Gestion des emprunts avec suivi des retours
## Modèles de données

Auteur
Champ - Type - Description
id - AutoField - Identifiant unique (clé primaire)
nom - CharField(100) - Nom de l'auteur

Relations :
Un auteur peut avoir plusieurs livres (relation One-to-Many)

Livre

Champ - Type - Description

id - AutoField - Identifiant unique (clé primaire)
titre - CharField(200) - Titre du livre
auteur - ForeignKey - Référence vers l'auteur (clé étrangère)
isbn - CharField(13) - Numéro ISBN unique

Méthodes :
est_disponible() : Vérifie si le livre est actuellement disponible

Relations :
Chaque livre appartient à un auteur (relation Many-to-One)
Un livre peut avoir plusieurs emprunts (relation One-to-Many)

Emprunt
Champ - Type - Description
id - AutoField - Identifiant unique (clé primaire)
livre - ForeignKey - Référence vers le livre emprunté
date_emprunt - DateField - Date de l'emprunt
date_retour - DateField - Date du retour (nullable)

Relations :
Chaque emprunt concerne un livre (relation Many-to-One)
## Questions répondues
Question 1 : Afficher le nombre de livres disponibles
Implémentation :
Dans le fichier views.py, fonction dashboard() :

livres_empruntes = Emprunt.objects.filter(date_retour__isnull=True).values_list('livre_id', flat=True)
livres_disponibles = Livre.objects.exclude(id__in=livres_empruntes).count()

Explication :

1. On récupère les IDs de tous les livres actuellement empruntés (dont la date de retour est null)
2. On exclut ces livres de la liste totale des livres
3. On compte le nombre de livres restants, qui représente les livres disponibles

Résultat : Le dashboard affiche le nombre exact de livres disponibles pour emprunt.

Question 2 : Afficher l'auteur qui a publié le plus de livres
Implémentation :
Dans le fichier views.py, fonction dashboard() :
auteur_top = Auteur.objects.annotate(nb_livres=Count('livres')).order_by('-nb_livres').first()
Explication :
1. annotate() : Ajoute un champ calculé nb_livres à chaque auteur
2. Count('livres') : Compte le nombre de livres associés à chaque auteur
3. order_by('-nb_livres') : Trie les auteurs par nombre de livres en ordre décroissant
4. .first() : Récupère le premier auteur (celui avec le plus de livres)
Résultat : Le dashboard affiche le nom de l'auteur le plus prolifique ainsi que son nombre de publications.
