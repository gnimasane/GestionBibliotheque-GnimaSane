from django.db import models
from django.utils import timezone


# Modèle Auteur
class Auteur(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Auteur"
        verbose_name_plural = "Auteurs"


# Modèle Livre
class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.ForeignKey(Auteur, on_delete=models.CASCADE, related_name='livres')
    isbn = models.CharField(max_length=13, unique=True)

    def __str__(self):
        return self.titre

    # Vérifier si le livre est disponible
    def est_disponible(self):
        # Un livre est disponible si aucun emprunt n'a date_retour = None
        return not self.emprunts.filter(date_retour__isnull=True).exists()

    class Meta:
        verbose_name = "Livre"
        verbose_name_plural = "Livres"


# Modèle Emprunt
class Emprunt(models.Model):
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE, related_name='emprunts')
    date_emprunt = models.DateField(default=timezone.now)
    date_retour = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.livre.titre} - {self.date_emprunt}"

    class Meta:
        verbose_name = "Emprunt"
        verbose_name_plural = "Emprunts"
        ordering = ['-date_emprunt']