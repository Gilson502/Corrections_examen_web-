from django import forms
from .models import Fichier
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile

class FichiersForm(forms.ModelForm):
    class Meta:
        model = Fichier
        fields = ['titre', 'fichier', 'description']

class FichierForm(forms.ModelForm):
    class Meta:
        model = Fichier
        exclude = ['utilisateur']

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']

    def _init_(self, *args, **kwargs):
        super()._init_(*args, **kwargs)
        self.fields['username'].help_text = ''
        self.fields['password1'].help_next = ''
        self.fields['password2'].help_next = ''





class UserProfileForm(forms.ModelForm):
    username = forms.CharField(label="Nom d'utilisateur", max_length=150)

    class Meta:
        model = Profile
        fields = ['photo', 'bio']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            self.fields['username'].initial = user.username

    def save(self, commit=True):
        profile = super().save(commit=False)
        if commit:
            profile.save()
            profile.user.username = self.cleaned_data['username']
            profile.user.save()
        return profile



