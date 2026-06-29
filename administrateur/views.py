from django.shortcuts import render, HttpResponseRedirect
from .forms import AdminRegistration
from .models import Admin

def add_show(request):
    if request.method == 'POST':
        fm = AdminRegistration(request.POST)
        if fm.is_valid():
            nm = fm.cleaned_data['name']
            em = fm.cleaned_data['email']
            pw = fm.cleaned_data['password']
            reg = Admin(name=nm, email=em, password=pw)
            reg.save()
            fm = AdminRegistration()
    else:
        fm = AdminRegistration()
    admins = Admin.objects.all()
    return render(request, 'administrateur/addandshow.html', {'form': fm, 'admins': admins})

def update_data(request, id):
    if request.method == 'POST':
        pi = Admin.objects.get(pk=id)
        fm = AdminRegistration(request.POST, instance=pi)
        if fm.is_valid():
            fm.save()
    else:
        pi = Admin.objects.get(pk=id)
        fm = AdminRegistration(instance=pi)
    return render(request, 'administrateur/updatestudent.html', {'form': fm})

def delete_data(request, id):
    if request.method == 'POST':
        pi = Admin.objects.get(pk=id)
        pi.delete()
        return HttpResponseRedirect('/administrateur/')
