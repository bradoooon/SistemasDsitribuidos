from django.urls import path
from general import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('json/', views.json, name='json'),
    path('html/', views.html, name='html'),
]