from django.urls import path
from usuarios import views

urlpatterns = [
    path('', views.homeUsuarios, name='homeUsuarios/'),
    path('listarUsuarios/', views.listarUsuarios, name='listarUsuarios'),
    path('crearUsuarios/', views.crearUsuarios, name='crearUsuarios'),
    path('editarUsuarios/<int:pk>/', views.editarUsuarios, name='editarUsuarios'),
    path('eliminarUsuarios/<int:pk>/', views.eliminarUsuarios, name='eliminarUsuarios'),
]
