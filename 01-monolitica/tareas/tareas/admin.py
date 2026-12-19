# QUÉ ES: la configuración del panel de administración (/admin/).
# PARA QUÉ SIRVE: permite al dueño del sitio ver y editar todas las tareas
# desde una pantalla lista para usar, sin programar nada más.
from django.contrib import admin

from .models import Tarea


@admin.register(Tarea)  # "Muestra las tareas en el panel de administración"
class TareaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "usuario", "terminada", "creada")  # columnas visibles
    list_filter = ("terminada",)  # filtro lateral: terminadas / pendientes
    search_fields = ("titulo",)  # caja de búsqueda por título
