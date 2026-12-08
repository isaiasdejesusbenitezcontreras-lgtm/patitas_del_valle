from django.shortcuts import render

def ver_carrito(request):
    return render(request, 'pedidos/carrito.html')
