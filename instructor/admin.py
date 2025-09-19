from django.contrib import admin
from .models import Instructor, Curso, Estudiante, Matricula, Leccion, ProgresoLeccion
@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "especialidad", "experiencia_años")
    search_fields = ("nombre", "email", "especialidad")
    list_filter = ("especialidad",)
    ordering = ("nombre",)
