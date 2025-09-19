from django.contrib import admin
from .models import Instructor, Curso, Estudiante, Matricula, Leccion, ProgresoLeccion

@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "fecha_registro")
    search_fields = ("nombre", "email")
    ordering = ("-fecha_registro",)