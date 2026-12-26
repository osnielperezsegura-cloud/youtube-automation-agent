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

## Personajes fijos: Elena y Jesus
Usarlos en los proximos videos, salvo que el usuario pida otros.
- Elena: joven adulta, pelo negro largo y rizado, aros dorados, chaqueta vaquera, camiseta negra "Young" con corona, vaqueros rotos. Voz ElevenLabs: Daniela `6Bch4F53YLySTOSunqQQ`.
- Jesus: pelo castano ondulado, barba, tunica crema, manto rojo, cinturon de cuerda. Sereno y con humor respetuoso, sin burla. Voz: Alejandro `dsq1JFp1QF3Mq1emwRpA`. Modelo `eleven_v4`.
- La imagen (`duo.png`), fondos y voces NO estan aqui (repositorio publico): pedir al usuario el paquete `kit-elena-jesus.zip`. No subirlos.
- Codigo en `personajes/`: `duo.py` (cara, boca, parpadeo, enojo, manos) y `film.py` (video completo de ejemplo, 1080x1920). Copiar `film.py` y cambiar textos, planos y tiempos:
  `python3 duo.py CARPETA`, `python3 film.py CARPETA test`, revisar `t1..t3.png`, y luego `python3 film.py CARPETA full`.
- Necesita ademas `opencv-python-headless`.
- Imagenes nuevas: pedir "3D CGI render, NOT a drawing, no outlines" (en Gamma, `type: photo`; con `scene` salieron dibujos 2D).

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

## Produccion en Blender (metodo por defecto)
- Los personajes completos (cuerpo, pelo, ropa, expresiones) se modelan en Blender; ya no hacen falta imagenes de IA ni `duo.png`.
- El codigo (`base.py`, `chars.py`, `cast.py`, `film.py`, `edit.py`) NO esta aqui (repositorio publico): pedir al usuario `kit-blender-elena-jesus.zip`. No subirlo.
- Instalar en un venv: `pip install bpy numpy opencv-python-headless pillow`. Malla base y expresiones: MPFB2 (datos CC0). Ajustar las rutas al principio de los archivos.
- Voces gratis: Piper `es_MX-claude-high` (Elena) y `es_MX-ald-medium` (Jesus). ElevenLabs solo si el usuario aprueba el gasto.
- Orden: voces, `film.py test CARPETA ANCHO MUESTRAS HILOS t1,t2`, miniatura de todo el movimiento, render en segundo plano (2 procesos de 2 hilos), `edit.py full`.
- Sin GPU: unos 25-35 s por cuadro a 648x1152 y 8 muestras con dos procesos a la vez. El render se puede reanudar.
- Reels: 10 a 16 s, titulo grande desde el cuadro 0, transformacion visible y llamada a compartir al final. Textos fuera del 20 % inferior.
