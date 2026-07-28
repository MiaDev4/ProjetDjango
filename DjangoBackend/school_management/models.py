from django.db import models
from django.contrib.auth.models import User

class Etudiant(models.Model):
    utilisateur= models.OneToOneField(User,on_delete=models.CASCADE,null=True,blank=True)
    matricule= models.CharField(max_length=250)
    prenom = models.CharField(max_length=250)
    nom = models.CharField(max_length=250)
    date_naissance = models.DateField(null=True)
    email = models.EmailField(null=True)
    adresse = models.CharField(max_length=250)
    telephone = models.IntegerField(null=True)
    filiere = models.CharField(max_length=150)
    image_profil = models.ImageField(upload_to="profils/",null=True,blank=True)   
    def __str__(self):
        return f"{self.prenom} {self.nom}"