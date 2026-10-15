from django.shortcuts import render
#Es necesario importar httpResponse para poder recibir respuestas en el navegador
from django.http import HttpResponse, JsonResponse

# Create your views here.
def homeInscripcion(request):
    return render(request, 'homeInscripciones.html')