from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_formations, name='liste_formations'),
    path('ajouter/', views.ajouter_formation, name='ajouter_formation'),
]