"""
URL configuration for MonProjetDjango project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from etudiant import views
from professeur import views as professeur_views
from administrateur import views as administrateur_views
from cours import views as cours_views
from login import views as login_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', login_views.login_view, name="login"),
    path('logout/', login_views.logout_view, name="logout"),
    path('',views.add_show, name="addandshow"),
    path('delete/<int:id>/', views.delete_data, name="deletedata"),
    path('update/<int:id>/', views.update_data, name="updatedata"),
    # Professeur CRUD
    path('professeur/', professeur_views.add_show, name="prof_addandshow"),
    path('professeur/delete/<int:id>/', professeur_views.delete_data, name="prof_deletedata"),
    path('professeur/update/<int:id>/', professeur_views.update_data, name="prof_updatedata"),
    # Administrateur CRUD
    path('administrateur/', administrateur_views.add_show, name="admin_addandshow"),
    path('administrateur/delete/<int:id>/', administrateur_views.delete_data, name="admin_deletedata"),
    path('administrateur/update/<int:id>/', administrateur_views.update_data, name="admin_updatedata"),
    # Cours
    path('cours/admin/', cours_views.admin_cours_list, name="cours_admin_list"),
    path('cours/admin/create/', cours_views.admin_cours_create, name="cours_admin_create"),
    path('cours/admin/<int:id>/update/', cours_views.admin_cours_update, name="cours_admin_update"),
    path('cours/admin/<int:id>/delete/', cours_views.admin_cours_delete, name="cours_admin_delete"),
    path('cours/professeur/', cours_views.professeur_cours_list, name="cours_prof_list"),
    path('cours/professeur/<int:cours_id>/', cours_views.professeur_cours_detail, name="cours_prof_detail"),
    path('cours/note/<int:cours_id>/<int:etudiant_id>/', cours_views.professeur_ajouter_note, name="ajouter_note"),
    path('cours/etudiant/', cours_views.etudiant_cours_list, name="cours_etudiant_list"),
    path('cours/etudiant/<int:cours_id>/', cours_views.etudiant_cours_detail, name="cours_etudiant_detail"),
]
