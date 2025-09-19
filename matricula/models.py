from django.db import models

class Matricula(models.Model):
    estudiante = models.ForeignKey(estudiante, on_delete=models.CASCADE, related_name="matriculas")
    curso = models.ForeignKey(curso, on_delete=models.CASCADE, related_name="matriculas")
    fecha_matricula = models.DateField(auto_now_add=True)
    progreso = models.PositiveIntegerField(default=0)  # 0-100
    completado = models.BooleanField(default=False)
    calificacion_final = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)

    class Meta:
        unique_together = ("estudiante", "curso")

    def _str_(self):
        return f"{self.estudiante.nombre} - {self.curso.titulo}"
