from django.shortcuts import render


def ver_carrito(request):
    return render(request, "app_pedidos/carrito.html", {"items": [], "total": 0})
def mis_pedidos(request):
    return render(request, "app_pedidos/mis_pedidos.html", {"pedidos": []})