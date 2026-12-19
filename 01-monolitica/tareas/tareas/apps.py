# QUÉ ES: la "ficha de identidad" de la app de tareas.
# PARA QUÉ SIRVE: Django la lee para reconocer la app llamada "tareas".
# Normalmente no se modifica.
from django.apps import AppConfig


class TareasConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "tareas"  # debe coincidir con el nombre de la carpeta
