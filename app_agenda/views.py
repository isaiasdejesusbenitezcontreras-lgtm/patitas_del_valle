from django.shortcuts import render

def lista_servicios(request):
    return render(request, 'agenda/lista_servicios.html')
