from django.shortcuts import render
#Es necesario importar httpResponse para poder recibir respuestas en el navegador
from django.http import HttpResponse, JsonResponse

# Create your views here.
def home(request):
    return HttpResponse('<h2 style="color: blueviolet;">Respuesta HTTP<h2>')

def json(request):
    data = {'numeControl': '23370812', 'nombre': 'Brandon', 'semestre':9}
    return JsonResponse(data)

def html(request):
    return render(request, 'index.html')