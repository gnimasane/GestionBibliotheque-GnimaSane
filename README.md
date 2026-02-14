\# 📚 Gestion de Bibliothèque



\*\*Auteur :\*\* GNIMA SANE

\*\*Projet :\*\* Django - Gestion de Bibliothèque  



\## 📋 Description



Application web Django pour gérer une bibliothèque (livres, auteurs, emprunts).



\## ✨ Fonctionnalités



\- ✅ CRUD Auteurs

\- ✅ CRUD Livres  

\- ✅ CRUD Emprunts

\- ✅ Pagination (5 éléments par page)

\- ✅ Dashboard avec statistiques

\- ✅ Nombre de livres disponibles

\- ✅ Auteur avec le plus de livres



\## 🛠️ Technologies



\- Django 6.0

\- Python 3.14

\- Bootstrap 5

\- SQLite3



\## 🚀 Installation

```bash

\# Cloner le projet

git clone https://github.com/VotreUsername/GestionBibliotheque-VotreNom.git

cd GestionBibliotheque-VotreNom



\# Créer environnement virtuel

python -m venv venv

venv\\Scripts\\Activate



\# Installer dépendances

pip install -r requirements.txt



\# Migrations

python manage.py migrate



\# Créer super utilisateur

python manage.py createsuperuser



\# Lancer serveur

python manage.py runserver

```



\## 📊 Accès



\- Application : http://127.0.0.1:8000/

\- Admin : http://127.0.0.1:8000/admin/



\## 🎯 Questions répondues



\### 1. Nombre de livres disponibles

Affichage sur le dashboard avec calcul des livres non empruntés.



\### 2. Auteur avec le plus de livres

Affichage sur le dashboard avec annotation et comptage.

