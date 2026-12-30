---
name: estilo-narrador-stickman
description: Videos 9:16 en espanol con un narrador stickman (gorra roja hacia atras, lentes, chaqueta de mezclilla), fondos ilustrados suaves, boca sincronizada y subtitulos de una palabra. Usar cuando se pida "el estilo del narrador".
---

# Narrador stickman

Todo se dibuja con codigo. Sin creditos: voz gratuita de edge-tts (`es-MX-JorgeNeural`).
El ejemplo incluido es David y Goliat (4 escenas, unos 23 s).

## El estilo (no cambiarlo sin que lo pidan)
- Narrador: cabeza blanca grande, contorno negro grueso, piernas de palitos, gorra roja hacia atras, lentes, chaqueta azul, camiseta amarilla.
- Fondos en tonos suaves, uno por escena, con menos contraste que el narrador.
- Subtitulos de UNA palabra, negro sobre amarillo, abajo.
- Primera frase: pregunta de impacto. Ultima: pregunta para comentar.
- Entra caminando, gesticula, parpadea, cambia de cara; boca con varias formas (A, E, O, U, F, M).
- Musica suave bajo la voz y un efecto en cada cambio de escena.

## Hacer un video nuevo
1. Copiar `make.py` y `film.js` a una carpeta de trabajo (fuera del repositorio).
2. En `make.py`: cambiar las frases de `TXT`. Si no son 4, ajustar `range(4)`. Quitar o adaptar `hitw`/`CAY` (momento de la caida de Goliat, propio del ejemplo).
3. En `film.js`: dibujar los fondos en `scene()`, ajustar la actuacion (`acts`: segundo, gesto, cara), la posicion del narrador `x` y los planos cercanos `close`.
4. `python make.py test` y revisar `test.png`; luego `python make.py full` (sale `narrador.mp4`).

## Requisitos
`pip install edge-tts playwright numpy`, Chromium de Playwright y ffmpeg.
Si edge-tts falla por certificado detras de un proxy, agregar el certificado del proxy al paquete `certifi`; no desactivar la verificacion.
