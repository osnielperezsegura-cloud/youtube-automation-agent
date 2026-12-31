# Motor de guiones de Elena y Jesus

Es la parte principal del motor: primero el guion, despues la imagen. Las reglas comunes siguen en `skills/guion.md`; aqui se aplican y se comprueban.

## Pasos
1. Elegir estructura: `python3 guion.py estructuras`.
2. Crear la plantilla: `python3 guion.py nuevo ESTRUCTURA SEGUNDOS SALIDA.json`. Cada paso dice su funcion, quien habla, sus segundos y sus palabras.
3. Escribir titulo y miniatura ANTES que el dialogo: fijan el conflicto que la historia tiene que cumplir.
4. Escribir las lineas. `abre` y `cierra` llevan las letras de `preguntas`.
5. `python3 guion.py revisar GUION.json` hasta que diga GUION CORRECTO. Los avisos se valoran.
6. `python3 guion.py tabla GUION.json` y pedir aprobacion. Tras aprobarlo no se cambia el texto.
7. Anotar el misterio en `skills/misterios.md`. El mismo JSON, copiado como `CARPETA/guion.json`, es el que lee `../motor/voz.py`.

## Que estructura elegir
| Estructura | Para | Que hace seguir mirando |
|---|---|---|
| `dilema` | Decision con precio | La eleccion facil cobra cada vez mas |
| `queja` | Reel de humor cotidiano | La exageracion se vuelve contra Elena |
| `objeto` | Intriga | Cada respuesta trae una pregunta peor |
| `caminos` | Que pasaria si... | La misma escena con dos elecciones |
| `espera` | Emocion | Una hora limite |

No repetir la misma estructura dos veces seguidas. Solo `queja` se apoya en resultados de la cuenta; las demas son hipotesis que hay que comprobar con retencion y CTR.

## Como hablan
- Elena: exagera, se contradice, se equivoca primero. Frases cortas y de hoy.
- Jesus: pocas palabras, calma y humor suave. Pregunta mas que explica; nunca decide por ella. Menos de la mitad de las palabras.
- Un personaje no cuenta lo que ya se ve. Lo importante se dice con un hecho, un objeto o un silencio (`silencio`: segundos).
- La ensenanza cabe en una frase y va en `respuesta`, nunca al final.

## Titulo
- Tres opciones por video (`titulos`), una elegida. Pregunta o dilema que cualquiera pueda imaginar, sin nombres que solo conoce el canal, 70 letras o menos.
- `secreto`: palabras del giro y del misterio. Ni titulos ni miniatura pueden usarlas.

## Miniatura
- UN conflicto con contraste (`contraste`): vivo/gris, si/no, hoy/ayer. Una cara clara, un objeto grande, de 1 a 4 palabras.
- No repite palabras del titulo: el titulo plantea la premisa y la miniatura ensena la decision.
- Se dibuja con `../motor/miniatura.py` y su imagen oficial. Ejemplo: `historias/la-hoja-arrancada.miniatura.js`, para horizontal y vertical.

## Lo que el revisor no puede juzgar
Si la historia emociona, si el chiste funciona, si el dialogo suena natural y si la teologia es correcta. Leerlo en voz alta antes de ensenarlo. `comprobado` en el versiculo solo se pone tras cotejar el texto con su version.
