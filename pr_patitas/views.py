from django.shortcuts import render

def inicio (request):
    return render(request, 'inicio.html')

def perfil(request):
    return render(request, 'app_usuarios/perfil.html')
