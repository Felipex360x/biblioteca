# QUÉ ES: el panel de configuración de todo el proyecto.
# PARA QUÉ SIRVE: aquí se decide qué piezas usa la app, dónde se guardan los
# datos, el idioma, la zona horaria y cómo se comporta al publicarse en internet.

import os
from pathlib import Path

# Carpeta principal del proyecto; sirve para ubicar los demás archivos.
BASE_DIR = Path(__file__).resolve().parent.parent

# Clave secreta que protege las sesiones. En internet se toma de una variable
# de entorno (Render la genera); la de aquí es solo para probar en tu computador.
SECRET_KEY = os.environ.get("SECRET_KEY", "clave-solo-para-desarrollo")
# DEBUG=True muestra errores detallados (útil al programar, peligroso en internet).
DEBUG = os.environ.get("DEBUG", "True") == "True"

# Direcciones desde las que se permite abrir el sitio.
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]
RENDER_HOST = os.environ.get("RENDER_EXTERNAL_HOSTNAME")
if RENDER_HOST:
    ALLOWED_HOSTS.append(RENDER_HOST)

# Lista de "piezas" activadas: administración, usuarios, sesiones y nuestra app "tareas".
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "tareas",
]

# Filtros por los que pasa cada visita: seguridad, archivos estáticos, sesiones,
# protección contra formularios falsos (csrf) y reconocimiento del usuario.
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# Archivo que contiene el índice de direcciones (config/urls.py).
ROOT_URLCONF = "config.urls"

# Dónde buscar las plantillas (las páginas HTML) y qué datos les llegan.
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# Punto de entrada para el servidor de internet (ver wsgi.py).
WSGI_APPLICATION = "config.wsgi.application"

# Base de datos: un archivo SQLite llamado db.sqlite3, sin instalar nada extra.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Reglas para contraseñas: no muy parecidas al usuario, mínimo de largo,
# no comunes y no solo números.
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# Idioma y zona horaria de la aplicación.
LANGUAGE_CODE = "es"
TIME_ZONE = "America/Bogota"
USE_I18N = True
USE_TZ = True

# Archivos estáticos (CSS, imágenes). WhiteNoise los entrega en internet
# sin necesitar un servidor aparte.
STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}

# Tipo de número que se usa como identificador (id) de cada registro.
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Navegación de sesión: a dónde enviar a quien no ha iniciado sesión,
# y a dónde llevar al usuario después de entrar o salir.
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "lista"
LOGOUT_REDIRECT_URL = "login"
