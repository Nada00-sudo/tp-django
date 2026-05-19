from django.shortcuts import render, redirect
from .models import Formation
from .forms import FormationForm


def liste_formations(request):
    formations = Formation.objects.all()
    return render(request, 'formations/liste_formations.html', {
        'formations': formations
    })


def ajouter_formation(request):
    if request.method == 'POST':
        form = FormationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('liste_formations')
    else:
        form = FormationForm()

    return render(request, 'formations/ajouter_formation.html', {
        'form': form
    })