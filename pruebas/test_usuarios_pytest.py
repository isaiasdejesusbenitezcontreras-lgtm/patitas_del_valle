import pytest
from django.urls import reverse

from app_usuarios.views import validar_registro

DATOS = {
    "username": "laura", "first_name": "Laura", "last_name": "Gómez", "email": "laura@correo.example",
    "telefono": "3001234567", "direccion": "Calle 5 # 38-20", "barrio": "San Fernando",
}


@pytest.mark.django_db
def test_registro_valido_no_tiene_errores():
    assert validar_registro(DATOS, "ClaveSegura#2026", "ClaveSegura#2026") == []


@pytest.mark.django_db
@pytest.mark.parametrize(
    "cambios, texto_del_error",
    [
        ({"username": ""}, "nombre de usuario es obligatorio"),
        ({"first_name": ""}, "nombre es obligatorio"),
        ({"email": "sin-arroba"}, "correo electrónico no es válido"),
        ({"telefono": "30012ab"}, "solo números"),
    ],
    ids=["sin usuario", "sin nombre", "correo malo", "teléfono con letras"],
)
def test_registro_rechaza_datos_invalidos(cambios, texto_del_error):
    errores = validar_registro({**DATOS, **cambios}, "ClaveSegura#2026", "ClaveSegura#2026")
    assert any(texto_del_error in error for error in errores)


@pytest.mark.django_db
def test_contrasenas_distintas():
    errores = validar_registro(DATOS, "ClaveSegura#2026", "otra")
    assert "Las contraseñas no coinciden." in errores


@pytest.mark.django_db
def test_registro_por_formulario_crea_usuario_y_rol(client, django_user_model):
    respuesta = client.post(reverse("registro"), {**DATOS, "password": "ClaveSegura#2026", "password2": "ClaveSegura#2026"})
    assert respuesta.status_code == 302
    usuario = django_user_model.objects.get(username="laura")
    assert usuario.groups.filter(name="Cliente").exists()


def test_perfil_exige_sesion(client, db):
    respuesta = client.get(reverse("perfil"))
    assert respuesta.status_code == 302
    assert reverse("login") in respuesta.url


def test_perfil_con_sesion(cliente_con_sesion):
    assert cliente_con_sesion.get(reverse("perfil")).status_code == 200