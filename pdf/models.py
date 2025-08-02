from django.db import models 
from django.contrib.auth.models import User



from django.contrib.auth.models import User

class Fichier(models.Model):
    titre = models.CharField(max_length=255)
    description = models.TextField()
    fichier = models.FileField(upload_to='uploads/')
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE, related_name='fichiers')
    
    utilisateurs_autorises = models.ManyToManyField(User, related_name='fichiers_autorises', blank=True)

    # Autres champs : likes, date de publication, etc.
    
    def __str__(self):
        return self.titre



class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    photo = models.ImageField(upload_to='photos_profil/', default='default.jpg')
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username

class DemandeAcces(models.Model):
    EN_ATTENTE = 'en_attente'
    ACCEPTE = 'accepte'
    REFUSE = 'refuse'

    STATUT_CHOICES = [
        (EN_ATTENTE, 'En attente'),
        (ACCEPTE, 'Acceptée'),
        (REFUSE, 'Refusée'),
    ]

    demandeur = models.ForeignKey(User, related_name='demandes_faites', on_delete=models.CASCADE)
    proprietaire = models.ForeignKey(User, related_name='demandes_recues', on_delete=models.CASCADE)
    fichier = models.ForeignKey(Fichier, on_delete=models.CASCADE)
    date_demande = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default=EN_ATTENTE)

    def __str__(self):
        return f"Demande de {self.demandeur} à {self.proprietaire} pour {self.fichier} ({self.get_statut_display()})"

class Like(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE)
    fichier = models.ForeignKey(Fichier, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('utilisateur', 'fichier')  # Un seul like par utilisateur par fichier

    def __str__(self):
        return f"{self.utilisateur.username} aime {self.fichier.titre}"
