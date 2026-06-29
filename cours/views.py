from django.shortcuts import render, HttpResponseRedirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Cours, Note
from .forms import CoursForm, NoteForm
from etudiant.models import User

# Admin - Voir tous les cours et créer
def admin_cours_list(request):
    cours = Cours.objects.all()
    return render(request, 'cours/admin_cours_list.html', {'cours': cours})

def admin_cours_create(request):
    if request.method == 'POST':
        fm = CoursForm(request.POST)
        if fm.is_valid():
            fm.save()
            return HttpResponseRedirect('/cours/admin/')
    else:
        fm = CoursForm()
    return render(request, 'cours/admin_cours_form.html', {'form': fm, 'title': 'Créer un cours'})

def admin_cours_update(request, id):
    cours = get_object_or_404(Cours, pk=id)
    if request.method == 'POST':
        fm = CoursForm(request.POST, instance=cours)
        if fm.is_valid():
            fm.save()
            return HttpResponseRedirect('/cours/admin/')
    else:
        fm = CoursForm(instance=cours)
    return render(request, 'cours/admin_cours_form.html', {'form': fm, 'title': f'Modifier: {cours.nom}'})

def admin_cours_delete(request, id):
    cours = get_object_or_404(Cours, pk=id)
    if request.method == 'POST':
        cours.delete()
        return HttpResponseRedirect('/cours/admin/')
    return render(request, 'cours/confirm_delete.html', {'object': cours})

# Professeur - Voir ses cours et ajouter des notes
def professeur_cours_list(request):
    from professeur.models import Professeur
    # La page est généralement accédée après authentification admin
    # Pour maintenant, on affiche tous les cours
    # TODO: Implémenter l'authentification des professeurs
    cours = Cours.objects.all()
    return render(request, 'cours/professeur_cours_list.html', {'cours': cours})

def professeur_ajouter_note(request, cours_id, etudiant_id):
    cours = get_object_or_404(Cours, pk=cours_id)
    etudiant = get_object_or_404(User, pk=etudiant_id)
    
    note, created = Note.objects.get_or_create(cours=cours, etudiant=etudiant)
    
    if request.method == 'POST':
        fm = NoteForm(request.POST, instance=note)
        if fm.is_valid():
            fm.save()
            return HttpResponseRedirect(f'/cours/professeur/{cours_id}/')
    else:
        fm = NoteForm(instance=note)
    return render(request, 'cours/ajouter_note.html', {'form': fm, 'cours': cours, 'etudiant': etudiant})

def professeur_cours_detail(request, cours_id):
    cours = get_object_or_404(Cours, pk=cours_id)
    notes = Note.objects.filter(cours=cours)
    return render(request, 'cours/professeur_cours_detail.html', {'cours': cours, 'notes': notes})

# Etudiant - Voir ses cours et ses notes
def etudiant_cours_list(request):
    # Récupérer tous les cours où l'étudiant est inscrit
    try:
        etudiant = User.objects.get(id=request.user.id)
        cours = Cours.objects.filter(etudiants=etudiant)
    except:
        cours = Cours.objects.none()
    return render(request, 'cours/etudiant_cours_list.html', {'cours': cours})

def etudiant_cours_detail(request, cours_id):
    cours = get_object_or_404(Cours, pk=cours_id)
    try:
        etudiant = User.objects.get(id=request.user.id)
        note = Note.objects.get(cours=cours, etudiant=etudiant)
    except Note.DoesNotExist:
        note = None
    return render(request, 'cours/etudiant_cours_detail.html', {'cours': cours, 'note': note})
