from django.contrib import admin
from .models import Instructor, Curso, Estudiante, Matricula, Leccion, ProgresoLeccion

@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ("estudiante", "curso", "fecha_matricula", "progreso", "completado", "calificacion_final")
    list_filter = ("completado", "curso")
    search_fields = ("estudiante_nombre", "curso_titulo")
    ordering = ("-fecha_matricula",)
    autocomplete_fields = ("estudiante", "curso")  # para facilitar selección si hay muchos

