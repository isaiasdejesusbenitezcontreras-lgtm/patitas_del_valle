import pytest
from django.urls import reverse


def agregar(client, producto, cantidad=1):
    return client.post(reverse("agregar_al_carrito", args=[producto.id]), {"cantidad": cantidad})


def test_agregar_guarda_en_la_sesion(client, producto):
    agregar(client, producto, 2)
    assert client.session["carrito"] == {str(producto.id): 2}


def test_no_se_puede_superar_el_stock(client, producto):
    agregar(client, producto, producto.stock + 1)
    assert "carrito" not in client.session


@pytest.mark.parametrize("cantidad_texto, esperada", [("3", 3), ("abc", 1), ("", 1), ("0", 1)])
def test_cantidades_raras_no_rompen_el_sitio(client, producto, cantidad_texto, esperada):
    client.post(reverse("agregar_al_carrito", args=[producto.id]), {"cantidad": cantidad_texto})
    assert client.session["carrito"][str(producto.id)] == esperada


def test_agregar_requiere_post(client, producto):
    assert client.get(reverse("agregar_al_carrito", args=[producto.id])).status_code == 405


def test_total_del_carrito(client, producto, producto_agotado):
    agregar(client, producto, 2)
    respuesta = client.get(reverse("ver_carrito"))
    assert "$200.000" in respuesta.content.decode()


def test_vaciar(client, producto):
    agregar(client, producto)
    client.post(reverse("vaciar_carrito"))
    assert client.session["carrito"] == {}