from django.db import models

class Leccion(models.Model):
    curso = models.ForeignKey(curso, on_delete=models.CASCADE, related_name="lecciones")
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    orden = models.PositiveIntegerField()
    duracion_minutos = models.PositiveIntegerField()

    class Meta:
        ordering = ["orden"]

    def _str_(self):
        return f"{self.orden}. {self.titulo}"


