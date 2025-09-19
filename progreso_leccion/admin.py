from django.contrib import admin
from .models import Instructor, Curso, Estudiante, Matricula, Leccion, ProgresoLeccion

@admin.register(ProgresoLeccion)
class ProgresoLeccionAdmin(admin.ModelAdmin):
    list_display = ("estudiante", "leccion", "completada", "fecha_completado")
    list_filter = ("completada", "leccion__curso")
    search_fields = ("estudiante_nombre", "leccion_titulo")
    ordering = ("-fecha_completado",)
    autocomplete_fields = ("estudiante", "leccion")