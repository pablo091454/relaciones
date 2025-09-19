from django.db import models

class Curso(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    duracion_horas = models.PositiveIntegerField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    instructores = models.ManyToManyField(instructor, related_name="cursos")

    def _str_(self):
        return self.titulo
