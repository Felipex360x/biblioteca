# QUÉ ES: la descripción de los datos que guarda la app.
# PARA QUÉ SIRVE: cada "clase" es una tabla de la base de datos (como una hoja
# de Excel) y cada línea dentro de ella es una columna.
from django.conf import settings
from django.db import models


class Tarea(models.Model):
    """Una tarea pendiente de una persona."""

    # Dueño de la tarea. Si se borra el usuario, se borran también sus tareas.
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tareas",
    )
    # Nombre corto de la tarea (máximo 200 letras).
    titulo = models.CharField(max_length=200)
    # Detalle opcional (puede quedar vacío).
    descripcion = models.TextField(blank=True)
    # Indica si ya se hizo. Al crearla empieza como "no terminada".
    terminada = models.BooleanField(default=False)
    # Fecha y hora de creación; se llena sola.
    creada = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Orden de la lista: primero las pendientes y, dentro de ellas, las más nuevas.
        ordering = ["terminada", "-creada"]

    def __str__(self):
        # Texto que se muestra cuando se menciona la tarea (por ejemplo en el admin).
        return self.titulo
