from django.contrib import admin
from django.contrib.auth.hashers import make_password
from usuarios.models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('id', 'matricula', 'nombre', 'apellidos', 'email', 'rol', 'carrera', 'activo')
    list_filter = ('rol', 'activo', 'carrera')
    search_fields = ('matricula', 'nombre', 'apellidos', 'email')

    def save_model(self, request, obj, form, change):
        if not change or 'password' in form.changed_data:
            obj.password = make_password(obj.password)
        super().save_model(request, obj, form, change)