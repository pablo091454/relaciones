from django.contrib import admin
from .models import Instructor, Curso, Estudiante, Matricula, Leccion, ProgresoLeccion

@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "duracion_horas", "precio")
    search_fields = ("titulo", "descripcion")
    list_filter = ("instructores",)
    filter_horizontal = ("instructores",)  # para seleccionar varios instructores fácilmente
    ordering = ("titulo",)
