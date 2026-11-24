from django.urls import path
from catalogos import views

urlpatterns = [
    path('homeCatalogos/', views.homeCatalogos, name='homeCatalogos/'),
    path('listarCarreras/', views.listarCarreras, name='listarCarreras'),
    path('crearCarreras/', views.crearCarreras, name='crearCarreras'),
    path('editarCarreras/<int:pk>/', views.editarCarreras, name='editarCarreras'),
    path('eliminarCarreras/<int:pk>/', views.eliminarCarreras, name='eliminarCarreras')
]