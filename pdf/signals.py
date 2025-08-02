# pdf/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile  # avec un P majuscule, très important !

@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)  # Si user est nouveau → créer profil
    else:
        instance.profile.save()  # Si user est modifié → sauvegarder son profil
