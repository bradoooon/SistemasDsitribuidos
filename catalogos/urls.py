from django.urls import path
from catalogos import views

urlpatterns = [
    path('', views.homeCatalogos, name='homeCatalogos/'),
    path('listarCarreras/', views.listarCarreras, name='listarCarreras')
]