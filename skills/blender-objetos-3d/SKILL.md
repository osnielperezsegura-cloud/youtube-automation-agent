---
name: blender-objetos-3d
description: Modelar y renderizar objetos 3D con Blender sin ventana (paquete bpy) para usarlos como recortes con fondo transparente en los videos. Usar cuando un video necesite un objeto concreto (chancla, lentes, llave, Biblia, regalo) o el usuario mencione Blender.
---

# Objetos 3D con Blender

Blender funciona aqui sin ventana ni tarjeta grafica, desde Python. Un objeto sencillo a 700x1200 tarda unos 10 a 20 segundos.

## Pasos
1. Instalar una vez por sesion: `bash scripts/instalar.sh CARPETA`.
2. Copiar `scripts/objetos.py` y cambiar los objetos. Uso: `CARPETA/v/bin/python objetos.py CARPETA_SALIDA`. El ejemplo crea `chancla.png`, `lentes_mesa.png` y `lentes_frente.png`.
3. Mirar cada PNG sobre un fondo de color antes de usarlo.

## Piezas del script
- `nuevo(ancho, alto)`: escena vacia, Cycles, fondo transparente, color `Standard` (colores vivos).
- `mat(color, rugosidad, metal, barniz)`: material. Con barniz 0.3 a 0.8 parece plastico de dibujo animado.
- `tubo(puntos, radio, material)`: tiras, patillas, asas y cables, con una curva Bezier.
- `suela(z, alto, escala, material)`: ejemplo de contorno plano con grosor y borde redondeado. Cambiando los puntos `P` sirve para otras formas.
- `luz(...)` y `cam(...)`: apuntan solas al objeto.

## Estilo
- Bordes redondeados, colores vivos, una luz principal fuerte y otra calida del lado contrario.
- Para que parezca un objeto del video, animarlo en Remotion (entrar, temblar, girar). Renderizar cada cuadro en Blender solo si el objeto tiene que girar en 3D.

## Limites
- No modelar ni sustituir a Elena y Jesus: su diseno es fijo.
- Un personaje que camine y actue necesita modelo, huesos y pesos: es un trabajo aparte, no un recorte.
- Los renders con personajes o voces no se suben a este repositorio, que es publico.
