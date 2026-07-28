# from django.http import HttpResponse
# from rest_framework import viewsets
# from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Etudiant
from .serializers import UserEtudiantSerializer, Etudiant_serializer
from rest_framework import status

# def etudiants(request):
#     return HttpResponse("Hello Word")

# class MainView(viewsets.ModelViewSet):
#     queryset = Etudiant.objects.all()
#     serializer_class = Etudiant_serializer

# 1. API(endpoint) pour l'accès à la page d'accueil
@api_view(['GET'])
def accueil(request):
    return Response({"accueil":"Bienvenue sur la page d'accueil"})

# 2 API(endpoint) pour inscrire un utilisateur 
@api_view(['POST'])   
def etudiant_inscription(request):
    serializer = UserEtudiantSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
        
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

def inscription(request):
    # 2.1 inscription d'un nouvel utilisateur
    # 2.2 Filiere à definir, image profil à choisir
    etudiant_serializer = Etudiant_serializer(data=request.data)
    if etudiant_serializer.is_valid():
        etudiant_serializer.save()
        return Response(etudiant_serializer.data)
from django.contrib.auth import authenticate, login, logout

@api_view(['POST'])
def authentification(request):
    username = request.data.get("username")
    password = request.data.get("password")
    
    user = authenticate(request, username=username, password=password)
    
    if user is not None:
        login(request, user) # Creates the session
        return Response({"detail": "Login successful", "user_id": user.id}, status=status.HTTP_200_OK)
    else:
        return Response({"detail": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
    
@api_view(['POST'])
def deconnexion(request):
    logout(request)
    return Response({"detail": "Successfully logged out."}, status=status.HTTP_200_OK)

@api_view(['GET'])
def listeEtudiant(request):
    liste = Etudiant.objects.all()
    liste_serializer = Etudiant_serializer(liste,many=True)
    return Response(liste_serializer.data)

@api_view(['GET', 'PUT'])
def user_profile(request):
    try:
        etudiant = Etudiant.objects.get(utilisateur=request.user)
    except Etudiant.DoesNotExist:
        return Response(
            {"message": "Profil introuvable"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":
        serializer = Etudiant_serializer(etudiant)
        return Response(serializer.data)

    serializer = Etudiant_serializer(
        etudiant,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors,
                    status=status.HTTP_400_BAD_REQUEST)
    
    # if request.method == 'GET':
    #     serializer = Etudiant_serializer(utilsateur)
    #     return Response(serializer.data)
    
@api_view(['PUT'])
def modifier_profil(request, id):

    try:
        etudiant = Etudiant.objects.get(id=id)
    except Etudiant.DoesNotExist:
        return Response(
            {"message": "Etudiant introuvable"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = Etudiant_serializer(
        etudiant,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors,
                    status=status.HTTP_400_BAD_REQUEST)  


from django.contrib.auth.models import User

@api_view(['DELETE'])
def supprimer_compte(request, id):

    try:
        user = User.objects.get(id=id)
    except User.DoesNotExist:
        return Response(
            {"message":"Utilisateur introuvable"},
            status=status.HTTP_404_NOT_FOUND
        )

    user.delete()

    return Response(
        {"message":"Compte supprimé avec succès"},
        status=status.HTTP_200_OK
    )      
        
    
       