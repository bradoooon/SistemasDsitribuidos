from django.shortcuts import render
#Es necesario importar httpResponse para poder recibir respuestas en el navegador
from django.http import HttpResponse, JsonResponse

# Create your views here.
def home(request):
    return render(request, 'index.html')

def json(request):
    data = {'numeControl': '23370812', 'nombre': 'Brandon', 'semestre':9}
    return JsonResponse(data)

def html(request):
    return render(request, 'index.html')