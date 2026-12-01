# Librebria para encriptar la contraseña de usuarios
from django.contrib.auth.hashers import check_password, make_password
from django.db import models
from catalogos.models import carrera


class Usuario(models.Model):

    # Roles que existen en el sistema
    class RolChoices(models.TextChoices):
        ALUMNO = 'alumno', 'Alumno'
        DOCENTE = 'docente', 'Docente'
        ADMINISTRATIVO = 'administrativo', 'Administrativo'
        COORDINADOR = 'coordinador', 'Coordinador'
        TUTOR = 'tutor', 'Tutor'

    ROL_ESTILOS = {
        RolChoices.ALUMNO: {'bg': '#485416', 'text': '#FFFFFF'},
        RolChoices.DOCENTE: {'bg': '#D8FF42', 'text': '#1F2407'},
        RolChoices.ADMINISTRATIVO: {'bg': '#2F2F2F', 'text': '#FFFFFF'},
        RolChoices.COORDINADOR: {'bg': '#7E7B76', 'text': '#FFFFFF'},
        RolChoices.TUTOR: {'bg': '#B2ADA7', 'text': '#212529'},
    }

    nombre = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=80)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    activo = models.BooleanField(default=True)
    rol = models.CharField(max_length=20, choices=RolChoices.choices, default=RolChoices.ALUMNO)
    matricula = models.CharField(max_length=20, unique=True, null=True, blank=True)
    telefono = models.CharField(max_length=15, blank=True)
    carrera = models.ForeignKey(carrera, on_delete=models.SET_NULL, null=True, blank=True, related_name='usuarios')

    # Función para ordenar la tabla
    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        ordering = ['apellidos', 'nombre']

    # Función para encriptar la contraseña
    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def verify_password(self, raw_password):
        return check_password(raw_password, self.password)

    @property
    def rol_estilo(self):
        """Devuelve los colores HEX de fondo y texto según el rol del usuario."""
        return self.ROL_ESTILOS.get(self.rol, {'bg': '#6C757D', 'text': '#FFFFFF'})

    def __str__(self):
        return f'{self.nombre} {self.apellidos} ({self.email})'
