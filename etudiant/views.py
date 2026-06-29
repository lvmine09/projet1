from django.shortcuts import render,HttpResponseRedirect
from .forms import StudentRegistration
from .models import User
from cours.models import Cours, Note

def add_show(request):
    if request.method == 'POST':
        fm = StudentRegistration(request.POST)
        if fm.is_valid():
            # Save the form data
            nm = fm.cleaned_data['name']
            em = fm.cleaned_data['email']
            pw = fm.cleaned_data['password']
            reg = User(name=nm, email=em, password=pw)
            reg.save()
            # After saving, get updated list
            fm = StudentRegistration()
    else:
        fm = StudentRegistration()
    stud = User.objects.all()
    # Créer une liste d'étudiants avec leurs cours et notes
    etudiant_data = []
    for student in stud:
        cours_list = Cours.objects.filter(etudiants=student)
        notes = Note.objects.filter(etudiant=student)
        note_dict = {n.cours.id: n.note for n in notes}
        etudiant_data.append({
            'student': student,
            'cours': cours_list,
            'notes': note_dict
        })
    return render(request, 'etudiant/addandshow.html', {'form': fm, 'stu': stud, 'etudiant_data': etudiant_data})

# Cette fonction permet de modifier les informations
def update_data(request, id):
    if request.method == 'POST':
        pi = User.objects.get(pk=id)
        fm = StudentRegistration(request.POST, instance=pi)
        if fm.is_valid():
            fm.save()
    else:
        pi = User.objects.get(pk=id)
        fm = StudentRegistration(instance=pi)
    return render(request, 'etudiant/updatestudent.html', {'form': fm})

# Cette fonction permet de supprimer les données
def delete_data(request, id):
    if request.method == 'POST':
        pi = User.objects.get(pk=id)
        pi.delete()
        return HttpResponseRedirect('/')