from django.urls import reverse

from app_agenda.models import Cita
from app_usuarios.models import Mascota
from conftest import proxima_fecha


def test_catalogo_muestra_producto_disponible(client, producto):
    assert producto.nombre in client.get(reverse("lista_productos")).content.decode()


def test_catalogo_oculta_producto_no_disponible(client, producto):
    producto.disponible = False
    producto.save()
    assert producto.nombre not in client.get(reverse("lista_productos")).content.decode()


def test_detalle_de_producto_inexistente_da_404(client, db):
    assert client.get(reverse("detalle_producto", args=[9999])).status_code == 404


def test_mascota_con_edad_invalida_no_se_crea(cliente_con_sesion):
    cliente_con_sesion.post(reverse("nueva_mascota"), {"nombre": "Max", "especie": "PERRO", "raza": "", "edad_anios": "abc"})
    assert Mascota.objects.count() == 0


def test_cancelar_cita_cambia_el_estado(cliente_con_sesion, cliente, mascota, servicio):
    cita = Cita.objects.create(cliente=cliente, mascota=mascota, servicio=servicio, fecha_hora=proxima_fecha(1))
    cliente_con_sesion.post(reverse("cancelar_cita", args=[cita.id]))
    cita.refresh_from_db()
    assert cita.estado == "CANCELADA"