from django.contrib import admin

from .models import Etudiant

class EtudintAdmin(admin.ModelAdmin):
    list_display=("prenom","nom","date_naissance")
    
admin.site.register(Etudiant)
# Register your models here.
