from django.db import models

# Las clases se nombran de manera singular por estándar en Django
# Los modelos interactuan con el ORM de Python y SQL

class carrera(models.Model):
    
    # Atributos
    clave = models.CharField(max_length = 10, unique = True)
    nombre = models.CharField(max_length = 50)
    duracion = models.IntegerField(default = 10)

    # Métodos
    def __str__(self):
        return self.nombre


class plan(models.Model):

    clave = models.CharField(max_length = 20)
    nombre = models.CharField(max_length = 50)
    carrera = models.ForeignKey(carrera, on_delete = models.CASCADE)

    def __str__(self):
        return self.nombre

    # Sirve para que se visualize de manera diferente en el administrador el nombre del modelo
    class Meta:
        verbose_name_plural = 'Planes de Estudio'