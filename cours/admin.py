from django.contrib import admin
from .models import Cours, Note

@admin.register(Cours)
class CoursAdmin(admin.ModelAdmin):
    list_display = ('id', 'nom', 'professeur', 'date_creation')
    filter_horizontal = ('etudiants',)

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('id', 'etudiant', 'cours', 'note', 'date')
