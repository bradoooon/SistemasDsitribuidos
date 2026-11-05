from django.shortcuts import render, redirect
from catalogos.models import carrera
from catalogos.forms import CarreraForm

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

def crearCarreras(request):
    # Preguntamos si ya se presionó el botón que tiene el método POST ("Guardar")
    if request.method == 'POST':
        form = CarreraForm(request.POST)

        # Validamos que el formato del formulario sea valido 
        if form.is_valid():
            form.save()
            return redirect('listarCarreras')

    # Se abre formulario para captura
    else:
        form = CarreraForm()

    return render(request, 'crearCarreras.html', {'form':form})