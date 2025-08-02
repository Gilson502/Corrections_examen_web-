from django.urls import path
from .views import index, create_fichier, delete_fichier 
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from django.contrib.auth import views as auth_views
from . import views
#from .views import CustomLoginView
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from .views import NewLoginView
from django.contrib.auth.views import LogoutView




urlpatterns = [
    path('', views.choix_view, name='choix'),
    path('create/', create_fichier, name='create'),
    path('delete/<int:pk>/', delete_fichier, name='delete'),
    path('login/', auth_views.LoginView.as_view(template_name='new_login.html'), name='new_login'),
    path('logout/', LogoutView.as_view(next_page='choix'), name='logout'),
    path('register/', views.register, name ='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('', views.choix_view, name='choix'),
    path('home/', views.index, name='home'),
    path('connexion/', NewLoginView.as_view(), name='connexion'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    path('like/<int:fichier_id>/', views.like_fichier, name='like_fichier'),
    path('demander-acces/<int:fichier_id>/', views.demander_acces, name='demander_acces'),
    path('edit_profile/<str:username>/', views.edit_profile, name='edit_profile'),

    
    path('demande/<int:demande_id>/accepter/', views.accepter_demande, name='accepter_demande'),
    path('demande/<int:demande_id>/refuser/', views.refuser_demande, name='refuser_demande'),
   
    path('partager/<int:fichier_id>/', views.partager_fichier, name='partager_fichier'),
    path('fichier/modifier/<int:fichier_id>/', views.modifier_fichier, name='modifier_fichier'),
    path('fichier/<int:fichier_id>/voir/', views.voir_fichier, name='voir_fichier'),




    
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)