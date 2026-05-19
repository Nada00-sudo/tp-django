from django.urls import path
from . import views

urlpatterns = [
    path('', views.espace_etudiant, name='espace_etudiant'),
]