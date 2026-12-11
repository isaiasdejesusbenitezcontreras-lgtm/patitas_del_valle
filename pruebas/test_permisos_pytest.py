import pytest
from django.urls import reverse

from app_usuarios.permisos import crear_roles, es_administrador


def test_un_cliente_no_es_administrador(cliente):
    assert es_administrador(cliente) is False


def test_un_superusuario_si_es_administrador(django_user_model):
    jefe = django_user_model.objects.create_superuser("jefe", "jefe@correo.example", "ClaveSegura#2026")
    assert es_administrador(jefe) is True


def test_un_usuario_del_grupo_administrador_lo_es(cliente):
    _, grupo_admin = crear_roles()
    cliente.groups.add(grupo_admin)
    assert es_administrador(cliente) is True


def test_cliente_no_puede_cargar_datos_de_ejemplo(cliente_con_sesion):
    respuesta = cliente_con_sesion.get(reverse("inicializar"))
    assert respuesta.status_code == 302
    assert respuesta.url == reverse("inicio")


def test_administrador_si_puede_cargar_datos_de_ejemplo(admin_client):
    respuesta = admin_client.get(reverse("inicializar"))
    assert respuesta.status_code == 302
    assert respuesta.url == reverse("lista_productos")


@pytest.mark.parametrize("ruta", ["/admin/", "/admin/app_catalogo/producto/"])
def test_el_panel_exige_ser_administrador(cliente_con_sesion, ruta):
    assert cliente_con_sesion.get(ruta).status_code == 302