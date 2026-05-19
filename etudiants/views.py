from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def espace_etudiant(request):
    return render(request, 'etudiants/espace_etudiant.html')