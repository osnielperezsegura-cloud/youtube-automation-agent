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

## Preguntas abiertas (regla fija)
Nunca cerrar una pregunta sin haber abierto antes otra. El espectador siempre espera al menos una respuesta.
- Orden en cada paso: abrir la pregunta nueva y despues responder la anterior.
- La primera se abre en el gancho. La pregunta central (que elegira el protagonista) sigue abierta hasta el climax.
- Se abren con hechos e imagenes (una marca, un objeto perdido, una hora limite), no con frases como "quedate hasta el final".
- Toda pregunta se responde con algo ya mostrado. Solo la ultima queda abierta: la contesta el espectador en comentarios.
- Maximo tres abiertas a la vez, para no confundir.
- En la tabla del guion, anadir dos columnas: "abre" y "cierra". Si una fila cierra sin que antes se haya abierto otra, se reescribe.

Ejemplo de cadena:

| Paso | Abre | Cierra |
|---|---|---|
| Gancho | De quien es el billete del charco? | - |
| Regla y demostracion | En que lo gastara? | - |
| Escalada | Que busca el anciano en el suelo? | - |
| Relacion | Llegara al ultimo autobus? | Que buscaba: su pasaje |
| Misterio | Se lo devolvera, a costa de las zapatillas? | De quien es: la misma estrella |
| Climax | Que le queda a Tom? | En que lo gasta y si Julio llega |
| Cierre | Tu que habrias hecho? (queda abierta) | Que le queda: la estrella y la sonrisa |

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
- Ninguna pregunta se cierra sin otra ya abierta; al final solo queda la del espectador.
- El giro tiene pistas previas y el climax usa elementos ya mostrados.
- El final recompensa la espera sin explicar de mas.

## Produccion
- Dibujos y video por codigo (`utils/stickman-art.js`), sin creditos. IA de imagenes solo si el usuario la pide (`STICKMAN_ART=ai`).
- Lo prioritario es el guion y la narracion: no cambiar su estructura ni su gramatica al producir.
- Tom es fijo en todas las generaciones: `personajes/tom/FICHA.md` (diseno, paleta, expresiones, gestos, bocas, siempre/nunca). Se dibuja solo ejecutando `personajes/tom/tom.js`; `personajes/tom/pose.js` lo lleva a Cairo y SVG. El motor (`utils/stickman-art.js`) ya usa ese modelo para el protagonista.
- Version por defecto: `agresivo/` (vertical 1080x1920 u horizontal 1920x1080, canvas + Chromium). Cumple la regla de `CLAUDE.md`: motion graphics agresivos, subtitulos interactivos y graficos con luz.
  - `arte.js`: dibujos reutilizables (calle con tres climas, tienda, autobus, Julio, objetos, textos con volumen, particulas). Tom sale de `personajes/tom/tom.js`.
  - `motor.js`: camara, transiciones, golpes, gestos por palabra y subtitulos (`CLAVE`, `TONO`, `ICO`: palabras clave, colores e iconos).
  - Cada historia vive en `agresivo/historias/NOMBRE/`: `tomas.js` (una funcion `SC.nombre` por toma; `CLAVE`, `ICO` y `window.HUD` opcional), `historia.py` (`ANCHO`, `ALTO`, `BPM`, `TOMAS`: toma, parte, palabra que la dispara, numero de aparicion, transicion, calma; `GOLPES`; `sonido()`; `voz()` opcional) y `arte.js` opcional con sus objetos y personajes.
  - Para otra historia, copiar una carpeta y cambiarla: `tom20` es vertical y `llamada` es horizontal.
  - Horizontal: Tom a un lado y los titulos u objetos al otro, porque un titulo centrado arriba le tapa la cara. Subtitulos en y 955: la barbilla debe quedar por encima de y 880. En sustos, boca abierta (con `wow` y boca cerrada parece que sonrie).
  - Orden, en una carpeta fuera del repo (A = `animacion/`, G = `agresivo/`): `python3 $A/voz.py`, `python3 $A/tiempos.py 30 42 .22 2.9`, `python3 $G/hacer.py . HISTORIA datos`, `python3 $G/hacer.py . HISTORIA test` (hoja de revision; acepta segundos) y `python3 $G/hacer.py . HISTORIA full` (`agresivo.mp4`).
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
1. Guion en tabla (tiempo, quien, texto, en pantalla, abre, cierra) y pedir aprobacion.
2. Antes de gastar creditos en imagenes o voz, decir el costo y esperar el si.
3. Revisar fotogramas y audio antes de entregar.
