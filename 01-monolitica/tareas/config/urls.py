# QUÉ ES: el "índice de direcciones" de todo el sitio.
# PARA QUÉ SIRVE: cuando alguien escribe una dirección en el navegador,
# Django mira esta lista para saber a dónde mandarlo.
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # /admin/  -> panel de administración (para el dueño del sitio).
    path("admin/", admin.site.urls),
    # /cuentas/  -> pantallas de iniciar y cerrar sesión que Django ya trae hechas.
    path("cuentas/", include("django.contrib.auth.urls")),
    # Todo lo demás (la página principal, crear tareas...) lo maneja la app "tareas".
    path("", include("tareas.urls")),
]
