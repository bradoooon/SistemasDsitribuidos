from django.shortcuts import render
from catalogos.models import carrera

# Create your views here.
def homeCatalogos(request):
    return render(request, 'homeCatalogos.html')

def listarCarreras(request):   
    # Se recuperan registros del modelo Carrera
    carreras = carrera.objects.all()
    
    # Se construye el diccionario que se enviará al HTML con los datos que se van a renderizar
    data = {'carreras' : carreras}

    # Generar la renderización
    return render(request, 'listarCarreras.html', data)