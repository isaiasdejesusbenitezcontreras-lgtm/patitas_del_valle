from django.shortcuts import render

def ver_carrito(request):
    return render(request, 'pedidos/carrito.html')

def mis_pedidos(request):
    return render(request, 'pedidos/mis_pedidos.html')
