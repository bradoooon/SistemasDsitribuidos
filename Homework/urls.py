from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    #Ruta que se resuelve en un conjunto de rutas en una aplicación
    path('', include('general.urls')),
    path('catalogos/', include('catalogos.urls')),
    path('proyecto/', include('proyecto.urls')),
    path('inscripcion/', include('inscripcion.urls')),
    path('tutorias/', include('tutorias.urls')),
    path('usuarios/', include('usuarios.urls')),
]
