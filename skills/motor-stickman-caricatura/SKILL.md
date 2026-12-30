---
name: motor-stickman-caricatura
description: Motor para videos animados de monitos en estilo caricatura (cabeza blanca, contornos gruesos, luz calida) con labios y gestos sincronizados, motion graphics agresivos y render en paralelo. Usar cuando pidan "el estilo de Noe y el arca" u otra historia con este motor.
---

# Motor stickman caricatura

Ejemplo completo y aprobado: "Noe y el Arca" (1 minuto, 1920x1080). Todo se dibuja con codigo; no necesita creditos.

## Archivos
- `historia.json`: guion, voz, duracion, pausas y gestos por palabra. Empezar siempre aqui.
- `art.js`: dibujos (personaje, fondo, arca, animales, manos).
- `film.js`: escenas, camara, gestos, luz y motion graphics.
- `make.py`: voces (edge-tts), datos de labios y gestos, musica y efectos.
- `par.py`: render en paralelo.

## Uso
Copiar la carpeta a un directorio de trabajo y ejecutar ahi:

    pip install edge-tts playwright numpy    # ademas: ffmpeg y Chromium de Playwright
    python make.py test    # 9 fotogramas en test.png para revisar
    python make.py full    # video final

Si edge-tts da error SSL detras de un proxy, agregar el certificado del proxy al archivo de certifi (no desactivar la verificacion).

## Crear otra historia
1. `historia.json`: una escena por frase, con `id`, `texto`, `pausa` y `gestos` (palabra en MAYUSCULAS -> gesto).
   Gestos: rest, explain, point, sky, chest, open, fist, no, show, three, two, wave, both.
2. `art.js`: dibujar personajes y fondos nuevos con `cel()` (sombra + brillo + contorno) y `limb()`. Personajes originales.
3. `film.js`: el codigo de escenas, textos y encuadres es propio de Noe y busca cada escena por su `id`; reescribirlo para la historia nueva.
   Se reutilizan: `acting()`, `pip()`, `txt()`, `band()`, `speed()`, `rays()`, `grade()`, `shadow()` y la capa agresiva.

## Reglas que pidio el usuario
- Dibujar en este estilo; no usar su imagen de referencia como material del video. Mostrar una muestra y esperar aprobacion antes de animar.
- El personaje que habla mueve labios y gestos. Si la escena no lo muestra, va en recuadro (`pip`).
- Motion graphics agresivos siempre y cuidar la iluminacion.
- Horizontal, 1 minuto, salvo que pida otra cosa.

## Reglas de guion (pidio el usuario)
- Empezar directo en el tema, sin saludo ni introduccion.
- Despues del gancho, hacer una promesa que se cumpla al final.
- Lo que se nombra aparece en pantalla.
- No cerrar una interrogante sin antes abrir otra.
- Los datos deben ser verificables: comprobarlos en la fuente, mostrar la cita y distinguir dato de aplicacion.

## Revisar antes de entregar
- Que la cara del que habla no quede fuera del encuadre ni tapada por textos.
- No usar `ctx.filter` sobre muchos trazos (el render se vuelve muy lento): dibujar en una capa y filtrar la capa.
- Avisar que el audio no se puede escuchar desde aqui.
- Antes de publicar, revisar los terminos de uso de la voz.
