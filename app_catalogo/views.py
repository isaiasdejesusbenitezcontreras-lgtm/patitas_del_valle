from django.shortcuts import render

def lista_productos(request):
    return render(request, 'catalogo/lista_productos.html')
