# QUÉ ES: el "enchufe" entre el servidor de internet (gunicorn) y Django.
# PARA QUÉ SIRVE: cuando la app está publicada en Render, gunicorn usa este
# archivo para entregarle a Django cada visita que llega. No se modifica.
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
application = get_wsgi_application()
