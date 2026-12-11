from datetime import timedelta

import pytest
from django.utils import timezone

from app_catalogo.models import Categoria, Producto, Servicio
from app_usuarios.models import Mascota

CLAVE = "ClaveSegura#2026"


@pytest.fixture
def categoria(db):
    return Categoria.objects.create(nombre="Alimento")


@pytest.fixture
def producto(categoria):
    return Producto.objects.create(
        nombre="Concentrado adulto",
        categoria=categoria,
        precio=100000,
        stock=5,
    )


@pytest.fixture
def producto_agotado(categoria):
    return Producto.objects.create(
        nombre="Cuerda para morder",
        categoria=categoria,
        precio=12000,
        stock=0,
    )


@pytest.fixture
def cliente(django_user_model):
    """Un usuario cliente (sin sesión iniciada)."""
    return django_user_model.objects.create_user("ana", "ana@correo.example", CLAVE)


@pytest.fixture
def otro_cliente(django_user_model):
    return django_user_model.objects.create_user("pedro", "pedro@correo.example", CLAVE)


@pytest.fixture
def cliente_con_sesion(client, cliente):
    """El 'navegador de mentira' con la sesión de Ana ya iniciada."""
    client.force_login(cliente)
    return client


@pytest.fixture
def servicio(db):
    return Servicio.objects.create(
        nombre="Baño y corte",
        tipo="PELUQUERIA",
        precio=65000,
    )


@pytest.fixture
def mascota(cliente):
    return Mascota.objects.create(
        propietario=cliente,
        nombre="Rocky",
        especie="PERRO",
    )


def proxima_fecha(dia_semana, hora=10, minuto=0):
    """Próxima fecha futura (mínimo mañana) en el día pedido (lunes=0 ... domingo=6)."""
    ahora = timezone.localtime()
    dias = (dia_semana - ahora.weekday()) % 7 or 7
    return (ahora + timedelta(days=dias)).replace(
        hour=hora,
        minute=minuto,
        second=0,
        microsecond=0,
    )