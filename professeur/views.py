from django.shortcuts import render, HttpResponseRedirect
from .forms import ProfessorRegistration
from .models import Professeur
from cours.models import Cours

def add_show(request):
    if request.method == 'POST':
        fm = ProfessorRegistration(request.POST)
        if fm.is_valid():
            nm = fm.cleaned_data['name']
            em = fm.cleaned_data['email']
            pw = fm.cleaned_data['password']
            reg = Professeur(name=nm, email=em, password=pw)
            reg.save()
            fm = ProfessorRegistration()
    else:
        fm = ProfessorRegistration()
    profs = Professeur.objects.all()
    # Créer une liste de professeurs avec leurs cours et élèves
    prof_data = []
    for prof in profs:
        cours_list = Cours.objects.filter(professeur=prof)
        # Récupérer tous les élèves associés aux cours du professeur
        eleves_list = []
        for cours in cours_list:
            for etudiant in cours.etudiants.all():
                if etudiant not in [e['etudiant'] for e in eleves_list]:
                    eleves_list.append({'etudiant': etudiant, 'cours': cours})
        prof_data.append({
            'prof': prof,
            'cours': cours_list,
            'eleves': eleves_list
        })
    return render(request, 'professeur/addandshow.html', {'form': fm, 'profs': profs, 'prof_data': prof_data})

def update_data(request, id):
    if request.method == 'POST':
        pi = Professeur.objects.get(pk=id)
        fm = ProfessorRegistration(request.POST, instance=pi)
        if fm.is_valid():
            fm.save()
    else:
        pi = Professeur.objects.get(pk=id)
        fm = ProfessorRegistration(instance=pi)
    return render(request, 'professeur/updatestudent.html', {'form': fm})

def delete_data(request, id):
    if request.method == 'POST':
        pi = Professeur.objects.get(pk=id)
        pi.delete()
        return HttpResponseRedirect('/professeur/')
