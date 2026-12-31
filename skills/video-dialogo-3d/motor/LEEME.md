# Motor de Elena y Jesus

Hace el video completo por codigo, en vertical u horizontal, con motion graphics agresivos y subtitulos interactivos. No gasta creditos.

La imagen oficial (`duo.png`) solo se anima: boca, parpadeo, cejas, enojo, cabezas y mano. No se redibuja, no se regenera y no se retoca su cara, pelo, ropa ni colores.

## Que se reutiliza
- De Stickman (`../../video-stickman/agresivo`): golpes, transiciones, subtitulos, cartel de suscripcion y sonido. Un cambio alli afecta a las dos series: comprobar ambas.
- De esta serie: `../personajes/duo.py` (medidas de la cara) y las voces gratis Piper del kit.
- Reglas: `skills/guion.md`, `skills/misterios.md` y `CLAUDE.md` (titulo y miniatura).

## Preparar (una vez por sesion)
Carpeta de trabajo PRIVADA, fuera del repositorio:
```
CARPETA/duo.png            pagina privada "Elena y Jesus: referencia visual" del usuario
CARPETA/guion.json         el dialogo (ver historias/ejemplo/guion.json)
CARPETA/imagenes/*.png     fondos y objetos; el nombre del archivo es el nombre en el codigo
CARPETA/voces/*.onnx+.json huggingface.co/rhasspy/piper-voices: es_MX-claude-high (Elena), es_ES-davefx-medium (Jesus)
```
Paquetes: `numpy opencv-python-headless piper-tts faster-whisper playwright`, y `bpy` solo para `escenario.py`. Fuentes Lilita One y Permanent Marker instaladas; Anton va incluida.
Los fondos del kit privado (`fondos.zip`) sirven tal cual en `imagenes/`; si no estan, `escenario.py` crea cuarto, calle, plaza, moneda y sobre (unos 3 minutos).

## Pasos
1. Guion aprobado por el usuario y misterio final anotado.
2. `python3 motor/escenario.py CARPETA/imagenes [cuarto calle plaza moneda sobre]`
3. `python3 motor/voz.py CARPETA`: voces y tiempo de cada palabra. `"motor"`: `piper` (gratis), `edge` (gratis, por internet) o `archivos` (audios ya hechos; ElevenLabs solo con permiso).
4. Copiar `historias/ejemplo` y escribir `historia.py` (tomas, golpes, efectos, cartel) y `tomas.js` (dibujo de cada toma).
5. `python3 motor/hacer.py CARPETA HISTORIA datos`, luego `test` (crea `hoja.jpg`; se pueden dar segundos concretos) y, cuando este bien, `full` (crea `agresivo.mp4`).
6. Mirar los fotogramas y buscar cuadros negros antes de entregar.

`ANCHO,ALTO` en `historia.py` decide el formato: 1080,1920 (Instagram, Shorts) o 1920,1080 (YouTube).

## Piezas para `tomas.js`
- `toma(t,u,d,{fondo,plano,acerca,gira,estado,detras,delante,calma})`: fondo, luz y los dos personajes. Quien habla mueve la boca solo.
- Planos: `dos`, `elena`, `jesus`, `ojos`, `lejos`; en vertical `mano`; en horizontal `centro` y `der`. Tambien vale `[zoom,fx,fy,x,y]`.
- `libre(plano)` da `[x,y,ancho,alto]` de la zona sin caras. Poner ahi titulos, tarjetas y objetos: asi la toma sirve en los dos formatos.
- `estado`: `susto`, `pena`, `enojo`, `squint` (Elena), `jsusto` (Jesus), `eb`/`jb` parpados. De 0 a 1.
- `grito` (titulo), `globo` (dialogo o pensamiento), `tarjeta3`, `escribe` (a mano), `obj` (imagen), `llueve` (objetos que caen), `corazones`, `enfado`, `sudor`, `lagrima`, `en3` (punto de la cara en pantalla), `clave({color:'palabras'})`.
- `WT(linea,'palabra',n)`: segundo exacto en que suena una palabra.

## Limites
- Es una sola imagen: siempre estan juntos, Elena mira hacia arriba y Jesus sonrie. No caminan, no giran y no se separan. Lo que pide el guion se cuenta con planos, objetos, luz y gestos.
- Otra pose oficial necesita medir de nuevo ojos y boca en `duo.py`.
- No usar ojos ni bocas sueltos como grafico.
- `gris` y `enojo` cambian la luz o el gesto, no el diseno. En tomas emotivas usar `calma` y no poner el cartel.
