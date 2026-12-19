# QUÉ ES: las direcciones propias de la app de tareas.
# PARA QUÉ SIRVE: une cada dirección del navegador con la función (vista) que la atiende.
# Ejemplo: entrar a /nueva/ ejecuta views.crear. El "name" es un apodo para
# referirse a la dirección desde las plantillas.
from django.urls import path

from . import views

urlpatterns = [
    path("", views.lista, name="lista"),
    path("nueva/", views.crear, name="crear"),
    path("<int:pk>/editar/", views.editar, name="editar"),
    path("<int:pk>/alternar/", views.alternar, name="alternar"),
    path("<int:pk>/borrar/", views.borrar, name="borrar"),
    path("registro/", views.registro, name="registro"),
]
