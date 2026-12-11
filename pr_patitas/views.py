from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from app_usuarios.models import Mascota, Perfil


def inicio(request):
    return render(request, "inicio.html")


@login_required
def perfil(request):
    perfil_cliente, _ = Perfil.objects.get_or_create(usuario=request.user)
    mascotas = Mascota.objects.filter(propietario=request.user)
    return render(
        request,
        "app_usuarios/perfil.html",
        {
            "perfil": perfil_cliente,
            "mascotas": mascotas,
        },
    )