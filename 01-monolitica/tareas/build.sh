#!/usr/bin/env bash
# QUÉ ES: la receta que Render sigue cada vez que publica la app.
set -o errexit   # si un paso falla, se detiene todo

pip install -r requirements.txt           # 1. instala los programas necesarios
python manage.py collectstatic --no-input # 2. reúne los archivos de estilo
python manage.py migrate                  # 3. crea o actualiza las tablas de la base de datos
