from django.urls import include, path
# from rest_framework.routers import DefaultRouter
from . import views

# ------- Partie relative à la création des apis via routeur ----------
# # 1. Créer routeur  
# my_router = DefaultRouter()
# # 2. Renseigner endpoint et préciser la view 
# my_router.register(r'myEndPoint', MainView)
# ---------------------------------------------------------------------

# 3. Préparer la requête
urlpatterns = [
    # 1. django web application
    # path('school_management/',views.etudiants,name='etudiants')
    
    # 2. django api endpoint
    # -via routeur: path('school_management/', include(my_router.urls))
    
    # -via django_rest_framework
    # api1((tp))
    path('',views.accueil),
    # api2(tp)
    path('etudiant/inscription/',views.etudiant_inscription),
    path('inscription/',views.inscription),
    path('login/',views.authentification),
    path('logout/',views.deconnexion),
    path('liste_etudiant/',views.listeEtudiant),
    path('user_profil/',views.user_profile) ,
    path('modifier_profil/<int:id>/', views.modifier_profil),
    path('supprimer_compte/<int:id>/', views.supprimer_compte)
]

#Requête ainsi céée : localhost:8000/school_management/myEndPoint

