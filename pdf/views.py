from django.shortcuts import render, redirect
from .models import Fichier
from django.shortcuts import get_object_or_404 
from .forms import FichiersForm
from .forms import Fichier
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm
from django.shortcuts import redirect
from django.contrib.auth import login
from django.shortcuts import render
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.contrib import messages
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from .import views
from django.shortcuts import render, get_object_or_404, redirect
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from .models import Fichier
from django.contrib.auth.decorators import login_required
from .models import DemandeAcces
from .forms import UserProfileForm
from django.http import HttpResponse, HttpResponseForbidden
from .models import Profile
from .forms import FichierForm
from .models import Fichier, Like
from django.contrib.auth.decorators import login_required
from django.http import FileResponse


# Create your views here.
@login_required
def home(request):
    fichiers = Fichier.objects.all()
    return render(request, 'home.html', {'fichier': fichiers})

def choix_view(request):
    return render(request, 'choix.html')
def home_view(request):
    fichiers = Fichier.objects.all()
    fichiers_infos = []

    for fichier in fichiers:
        acces_autorise = (
            fichier.utilisateur == request.user or
            DemandeAcces.objects.filter(fichier=fichier, demandeur=request.user, statut='accepte').exists()
        )
        fichiers_infos.append({
            'fichier': fichier,
            'acces_autorise': acces_autorise
        })

    return render(request, 'home.html', {'fichiers_infos': fichiers_infos})



@login_required
@login_required
def profile_view(request, username):
    user_profile = get_object_or_404(User, username=username)
    fichiers = Fichier.objects.filter(utilisateur=user_profile)
    profile = get_object_or_404(Profile, user=user_profile)  # ← ajoute ceci !

    demandes = []
    if request.user == user_profile:
         demandes = DemandeAcces.objects.filter(proprietaire=user_profile, statut='en_attente')



    context = {
        'user_profile': user_profile,
        'profile': profile,  # ← et ça !
        'fichiers': fichiers,
        'demandes': demandes,
    }
    return render(request, 'profile.html', context)

    

@login_required
def edit_profile(request, username):
    user = get_object_or_404(User, username=username)

    if request.user != user:
        return HttpResponseForbidden("Tu n'as pas le droit de modifier ce profil.")

    # Crée ou récupère le profil lié à l'utilisateur
    profile, created = Profile.objects.get_or_create(user=user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile', username=username)
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'edit_profile.html', {'form': form})


 

@login_required
def demander_acces(request, fichier_id):
    fichier = get_object_or_404(Fichier, id=fichier_id)

    # ✅ Création d'une demande d'accès complète
    demande = DemandeAcces.objects.create(
        demandeur=request.user,
        fichier=fichier,
        proprietaire=fichier.utilisateur  # ✅ On récupère bien le proprio du fichier
    )

    return redirect('home')
@login_required
def demandes_recues(request):
    demandes = DemandeAcces.objects.filter(proprietaire=user_profile.user, statut='en_attente')

    return render(request, 'demandes_recues.html', {'demandes': demandes})


    return render(request, 'demandes_recues.html', {'demandes': demandes})


@login_required
def accepter_demande(request, demande_id):
    demande = get_object_or_404(DemandeAcces, id=demande_id)

    if demande.fichier.utilisateur != request.user:
        return HttpResponseForbidden("Tu ne peux pas accepter cette demande.")

    # Ajouter l'utilisateur à la liste des autorisés
    demande.fichier.utilisateurs_autorises.add(demande.demandeur)
    demande.fichier.save()

    # Supprimer la demande après acceptation
    demande.delete()

    return redirect('profile', username=request.user.username)

def like_fichier(request, fichier_id):
    fichier = get_object_or_404(Fichier, id=fichier_id)
    utilisateur = request.user

    # Vérifie si le like existe déjà
    if Like.objects.filter(fichier=fichier, utilisateur=utilisateur).exists():
        Like.objects.filter(fichier=fichier, utilisateur=utilisateur).delete()
    else:
        Like.objects.create(fichier=fichier, utilisateur=utilisateur)

    return redirect('home')

@login_required
def refuser_demande(request, demande_id):
    demande = get_object_or_404(DemandeAcces, id=demande_id, proprietaire=request.user)
    demande.statut = 'refuse'
    demande.save()
    return redirect('profile', username=request.user.username)

def register(request):
    if request.method == 'POST':
        form =CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form':form})

class NewLoginView(LoginView):
    template_name = 'new_login.html'

    
@login_required
def index(request):
    fichier = Fichier.objects.all().order_by('-id')
    utilisateur = request.user
    return render(request, 'home.html', {'fichier': fichier, 'utilisateur': utilisateur})

@login_required
def telecharger_fichier(request, fichier_id):
    fichier = get_object_or_404(Fichier, id=fichier_id)

    if fichier.utilisateur == request.user or DemandeAcces.objects.filter(
        fichier=fichier,
        demandeur=request.user,
        statut='accepte'
    ).exists():
        return FileResponse(fichier.fichier.open(), as_attachment=True)
    
    return HttpResponseForbidden("Tu ne peux pas télécharger ce fichier.")


@login_required
def create_fichier(request):
    if request.method == 'POST':
        form = FichiersForm(request.POST, request.FILES)
        if form.is_valid():
            fichier = form.save(commit=False)
            fichier.utilisateur = request.user
            fichier.save()
            return redirect('home')
    else:
        form = FichiersForm()
    return render(request, 'create.html', {'form': form})

    if form.is_valid():
        fichier = form.save(commit=False)
        fichier.utilisateur = request.user
        fichier.save()


        
@login_required
def delete_fichier(request, pk):
    fichier = get_object_or_404(Fichier, pk=pk)
    fichier.delete()
    return redirect('home')



@login_required
def voir_fichier(request, fichier_id):
    fichier = get_object_or_404(Fichier, id=fichier_id)

    # L'utilisateur est le propriétaire
    if fichier.utilisateur == request.user:
        return render(request, 'voir_fichier.html', {'fichier': fichier})

    # Vérifie si la demande a été acceptée
    demande_valide = DemandeAcces.objects.filter(
        fichier=fichier,
        demandeur=request.user,
        statut='accepte'
    ).exists()

    if demande_valide:
        return render(request, 'voir_fichier.html', {'fichier': fichier})
    
    return HttpResponseForbidden("Tu n'as pas accès à ce fichier.")


@login_required
def partager_fichier(request, fichier_id):
    fichier = get_object_or_404(Fichier, id=fichier_id, utilisateur=request.user)

    # Récupère les amis avec demande acceptée
    amis = User.objects.filter(
    id__in=DemandeAcces.objects.filter(
        fichier__utilisateur=request.user,
        statut='accepte'
    ).values_list('demandeur_id', flat=True)
)

    if request.method == 'POST':
        form = PartageFichierForm(request.POST, instance=fichier)
        form.fields['amis_autorises'].queryset = amis
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PartageFichierForm(instance=fichier)
        form.fields['amis_autorises'].queryset = amis

    return render(request, 'partager_fichier.html', {'form': form, 'fichier': fichier})


@login_required
def modifier_fichier(request, fichier_id):
    fichier = get_object_or_404(Fichier, id=fichier_id, utilisateur=request.user)

    if request.method == 'POST':
        form = FichierForm(request.POST, request.FILES, instance=fichier)
        if form.is_valid():
            form.save()
            return redirect('home')  # ou 'profile' si tu veux le rediriger vers son profil
    else:
        form = FichierForm(instance=fichier)

    return render(request, 'modifier_fichier.html', {'form': form, 'fichier': fichier})




