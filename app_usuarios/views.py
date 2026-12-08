from django.shortcuts import render, redirect
from django.contrib.auth import logout

def login_usuario(request):
    return render(request, 'usuarios/login.html')

def registro_usuario(request):
    return render(request, 'usuarios/registro.html')

def logout_usuario(request):
    logout(request)
    return redirect('inicio')
