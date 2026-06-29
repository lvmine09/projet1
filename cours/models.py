from django.db import models
from etudiant.models import User
from professeur.models import Professeur

class Cours(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    professeur = models.ForeignKey(Professeur, on_delete=models.SET_NULL, null=True, blank=True)
    etudiants = models.ManyToManyField(User, related_name='cours', blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.nom

class Note(models.Model):
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE)
    etudiant = models.ForeignKey(User, on_delete=models.CASCADE)
    note = models.FloatField(default=0)
    date = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['cours', 'etudiant']
    
    def __str__(self):
        return f"{self.etudiant.name} - {self.cours.nom}: {self.note}"
