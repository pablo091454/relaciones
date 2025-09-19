from django.db import models

class ProgresoLeccion(models.Model):
    estudiante = models.ForeignKey(estudiante, on_delete=models.CASCADE, related_name="progresos_lecciones")
    leccion = models.ForeignKey(leccion, on_delete=models.CASCADE, related_name="progresos")
    completada = models.BooleanField(default=False)
    fecha_completado = models.DateField(null=True, blank=True)

    class Meta:
        unique_together = ("estudiante", "leccion")

    def _str_(self):
        return f"{self.estudiante.nombre} - {self.leccion.titulo} ({'Completada' if self.completada else 'Pendiente'})"
