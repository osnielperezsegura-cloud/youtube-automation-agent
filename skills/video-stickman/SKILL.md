---
name: video-stickman
description: Opcion alternativa de estilo para videos - historias narradas con personajes Stickman. Usar solo cuando el usuario pida Stickman; el estilo por defecto sigue siendo video-dialogo-3d.
---

# Historia Stickman

Usar solo si el usuario pide Stickman. Si no dice la duracion o el formato (vertical u horizontal), preguntarlo.

## Formula
1. Gancho imposible: algo que rompe lo normal, entendible en segundos.
2. Regla extraordinaria: una sola, explicada en una frase.
3. Demostracion inmediata: una consecuencia visible antes de explicar.
4. Escalada: la misma regla, consecuencias distintas y mayores en cada escena.
5. Humor y obstaculos: alternar con la tension.
6. Relacion emocional: alguien a quien perder o proteger.
7. Misterio: una pista que cambia el objetivo.
8. Cuenta atras o meta: cifra, plazo o destino.
9. Climax: la regla inicial resuelve un peligro o decision.
10. Cierre circular: vuelve un detalle del inicio con otro significado.

## Voz narrativa
- Segunda persona y presente ("levantas el pie").
- Frases cortas para golpes y sorpresas, largas para contexto.
- Dialogos breves. Verbos que se puedan dibujar.
- La voz no describe lo que la imagen ya muestra.

## Imagen
- Siluetas legibles: la pose comunica la intencion.
- Un foco por plano; no repetir el mismo encuadre en cada etapa.
- Planos cortos para acciones, mas largos para decisiones.
- Personajes y escenas originales: reutilizar la estructura, no copiar videos ajenos.

## Plantilla
Premisa, regla, protagonista, obstaculo, primera consecuencia, escalada, relacion, giro, meta, climax, recompensa, cierre circular.

## Control de calidad
- El gancho se entiende sin explicacion y la demostracion llega pronto.
- Cada escena suma una consecuencia, pista o emocion.
- El giro tiene pistas previas y el climax usa elementos ya mostrados.
- El final recompensa la espera sin explicar de mas.

## Produccion
- Dibujos y video por codigo (`utils/stickman-art.js`), sin creditos. IA de imagenes solo si el usuario la pide (`STICKMAN_ART=ai`).
- Lo prioritario es el guion y la narracion: no cambiar su estructura ni su gramatica al producir.
- Tom es fijo en todas las generaciones: `personajes/tom/FICHA.md` (diseno, paleta, expresiones, gestos, bocas, siempre/nunca). Se dibuja solo ejecutando `personajes/tom/tom.js`; `personajes/tom/pose.js` lo lleva a Cairo y SVG. El motor (`utils/stickman-art.js`) ya usa ese modelo para el protagonista.
- Version por defecto: `agresivo/` (vertical 1080x1920, canvas + Chromium). Cumple la regla de `CLAUDE.md`: motion graphics agresivos, subtitulos interactivos y graficos con luz.
  - `arte.js`: dibujos reutilizables (calle con tres climas, tienda, autobus, Julio, objetos, textos con volumen, particulas). Tom sale de `personajes/tom/tom.js`.
  - `motor.js`: camara, transiciones, golpes, gestos por palabra y subtitulos (`CLAVE`, `TONO`, `ICO`: palabras clave, colores e iconos).
  - `tomas.js`: una funcion `SC.nombre` por toma. `hacer.py`: `TOMAS` (toma, parte, palabra que la dispara, transicion, calma), `GOLPES` y sonido.
  - Para otra historia, cambiar `tomas.js`, `TOMAS`, `GOLPES`, `CLAVE` y los efectos de `sonido()`.
  - Orden, en una carpeta fuera del repo (A = `animacion/`, G = `agresivo/`): `python3 $A/voz.py`, `python3 $A/tiempos.py 30 42 .22 2.9`, `python3 $G/hacer.py . datos`, `python3 $G/hacer.py . test` (hoja de revision; acepta segundos) y `python3 $G/hacer.py . full` (`agresivo.mp4`).
  - Requisitos: node, ffmpeg, Playwright para Python y las fuentes Lilita One y Permanent Marker (Google Fonts).
- Version anterior, mas simple: `animacion/` (ejemplo completo: Tom y los 20 dolares, vertical 1080x1920).
  - `stick.py`: munecos y objetos reutilizables (Tom, anciano, zapatos, billete, charco, carteles, tienda con persiana, autobus, reloj, lluvia, nubes).
  - `oficial.py`: Tom oficial en pycairo (requiere node). `figura(..., 'tom', ...)` ya lo usa; nunca dibujarlo de otra forma.
  - `film_tom.py`: escenas `b0`-`b9`, una por paso de la formula. Para otra historia, copiarlo y cambiar solo las escenas; cada accion se engancha a la palabra narrada con `T(paso, palabra)`.
  - Requisitos: `pip install edge-tts pycairo numpy`, ffmpeg y la fuente Comic Neue Bold.
  - Orden, en una carpeta de trabajo fuera del repo (A = ruta de `animacion/`): `python3 $A/voz.py`, `python3 $A/tiempos.py`, `python3 $A/sonido.py .`, `python3 $A/film_tom.py . t 1 5 10` (hoja de revision) y `python3 $A/film_tom.py . full`.

## Medidas de la version agresiva
- Una toma nueva cada 1 a 4 segundos (41 tomas en 88 s) y cada una con su propio encuadre, fondo y transicion.
- Todo objeto nombrado aparece en su palabra: usar `WT(parte, palabra, n)`; los golpes de imagen y de sonido salen de la misma lista `GOLPES`.
- Titulares entre y=200 y y=500; subtitulos en y=1465, fuera de la zona de botones de Shorts.
- La palabra activa ensancha su hueco para no pisar a las vecinas.
- Personajes con sombra en el suelo y luz de borde (`heroe`, `donJulio`, `actores`); luz de escena con `luces('oro'|'tarde'|'lluvia')`.
- Quien habla mueve los labios (`boca(t)`) y gesticula con la palabra (`gesto`).
- Sonido: bateria a 112 bpm, barridos, impactos y efectos por objeto, con la musica bajando bajo la voz; volumen final cerca de -14 LUFS.
- Antes de entregar: hoja de revision por toma, y comprobar que ningun texto tapa una cara ni sale cortado.

## Flujo
1. Guion en tabla (tiempo, quien, texto, en pantalla) y pedir aprobacion.
2. Antes de gastar creditos en imagenes o voz, decir el costo y esperar el si.
3. Revisar fotogramas y audio antes de entregar.
