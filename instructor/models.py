from django.db import models


class Instructor(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    especialidad = models.CharField(max_length=100)
    experiencia_años = models.PositiveIntegerField()

    def _str_(self):
        return self.nombre


        