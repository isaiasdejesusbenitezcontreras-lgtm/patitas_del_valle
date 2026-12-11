from django.urls import reverse

from app_pedidos.models import Pedido

ENTREGA = {"direccion_entrega": "Carrera 100 # 14-20", "metodo_pago": "CONTRA_ENTREGA", "notas": ""}


def test_pedido_descuenta_inventario(cliente_con_sesion, producto):
    cliente_con_sesion.post(reverse("agregar_al_carrito", args=[producto.id]), {"cantidad": 2})
    cliente_con_sesion.post(reverse("confirmar_pedido"), ENTREGA)

    producto.refresh_from_db()
    pedido = Pedido.objects.get()
    assert producto.stock == 3
    assert pedido.total == 200000
    assert pedido.detalles.count() == 1


def test_pedido_sin_direccion_no_se_crea(cliente_con_sesion, producto):
    cliente_con_sesion.post(reverse("agregar_al_carrito", args=[producto.id]))
    respuesta = cliente_con_sesion.post(reverse("confirmar_pedido"), {**ENTREGA, "direccion_entrega": ""})
    assert "La dirección de entrega es obligatoria." in respuesta.content.decode()
    assert Pedido.objects.count() == 0


def test_precio_congelado(cliente_con_sesion, producto):
    cliente_con_sesion.post(reverse("agregar_al_carrito", args=[producto.id]))
    cliente_con_sesion.post(reverse("confirmar_pedido"), ENTREGA)
    producto.precio = 999999
    producto.save()
    assert Pedido.objects.get().detalles.get().precio_unitario == 100000


def test_un_cliente_no_ve_el_pedido_de_otro(client, cliente, otro_cliente, producto):
    client.force_login(cliente)
    client.post(reverse("agregar_al_carrito", args=[producto.id]))
    client.post(reverse("confirmar_pedido"), ENTREGA)
    pedido = Pedido.objects.get()

    client.force_login(otro_cliente)
    assert client.get(reverse("detalle_pedido", args=[pedido.id])).status_code == 404