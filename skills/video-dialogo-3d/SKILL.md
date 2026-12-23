---
name: video-dialogo-3d
description: Estilo por defecto del usuario para todo video nuevo. Videos verticales de dialogo entre personajes de aspecto 3D (imagenes fijas animadas por codigo) con globos de texto, titulo, objetos que caen y tarjetas comparativas.
---

# Video de dialogo 3D

## Estilo
- 9:16 (720x1280, 30 fps), 30 a 60 s. Espanol.
- Dialogo: una persona se queja o pregunta; una mascota responde y lo demuestra.
- Estructura: gancho (0-3 s, titulo grande) - problema - solucion - desarrollo (bloques que repiten pregunta, numero y color, demostracion) - giro - llamada a la accion - remate que cierra el ciclo.
- Personajes originales. No copiar personajes, arte ni musica de otros creadores.
- Globos con las palabras clave resaltadas. Cuarto nocturno, luz calida.
- Cifras de ejemplo: indicarlo en pantalla.

## Flujo
1. Escribir el guion en una tabla (tiempo, quien, texto, en pantalla) y pedir aprobacion.
2. Imagenes: las da el usuario o se generan. Antes de gastar creditos, decir el costo y esperar el si.
   - Personajes: 9:16, fondo transparente o verde liso (#00FF00, sin ropa verde), misma cara, ropa, luz y encuadre.
   - Por pose: boca abierta y boca cerrada (solo cambia la boca).
   - Fondo: el escenario vacio, sin texto.
3. Voces: audios del usuario o TTS (una voz por personaje).
4. Copiar `ejemplo.json` a una carpeta de trabajo junto a los archivos, ajustarlo y ejecutar:
   `python3 -I skills/video-dialogo-3d/render.py carpeta/escena.json`
5. Revisar fotogramas, enviar el MP4 y avisar que el usuario escuche el audio.

Requisitos: ffmpeg, Python 3, Pillow, numpy.
Antes de publicar: revisar que el plan de la herramienta de voces/imagenes permita ese uso.
