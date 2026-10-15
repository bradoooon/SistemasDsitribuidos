from django.urls import path
from tutorias import views

urlpatterns = [
    path('', views.homeTutorias, name='homeTutorias/'),
]