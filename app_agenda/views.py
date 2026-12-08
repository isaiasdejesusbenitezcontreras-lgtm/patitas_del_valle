from django.shortcuts import render

def lista_servicios(request):
    return render(request, 'agenda/lista_servicios.html')
def mis_citas(request):
    return render(request, 'agenda/mis_citas.html')

