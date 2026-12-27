#!/bin/bash
# Instala Blender (paquete oficial bpy, unos 400 MB) en CARPETA/v. Uso: bash instalar.sh CARPETA
set -e
mkdir -p "$1"; cd "$1"
[ -x v/bin/python ] || uv venv -p 3.13 v
uv pip install -p v/bin/python bpy==5.3.1
v/bin/python -c "import bpy; print('Blender', bpy.app.version_string)"
