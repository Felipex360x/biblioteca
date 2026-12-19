#!/usr/bin/env python
# QUÉ ES: la "palanca de control" del proyecto.
# PARA QUÉ SIRVE: desde la terminal permite encender la app (runserver),
# crear la base de datos (migrate) o crear un administrador (createsuperuser).
# Normalmente no se modifica.
import os
import sys


def main():
    # Le indica a Django dónde está el archivo de configuración principal.
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line
    # Ejecuta el comando que escribimos en la terminal.
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
