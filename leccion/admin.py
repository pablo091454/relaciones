from django.contrib import admin
from .models import Instructor, Curso, Estudiante, Matricula, Leccion, ProgresoLeccion

@admin.register(Leccion)
class LeccionAdmin(admin.ModelAdmin):
    list_display = ("curso", "orden", "titulo", "duracion_minutos")
    list_filter = ("curso",)
    search_fields = ("titulo", "curso__titulo")
    ordering = ("curso", "orden")


