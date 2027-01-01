# Reglas de guion para todas las historias

Valen para Stickman (Tom) y para Elena y Jesus. Cada estilo conserva su formula y su forma de hablar.

En la tabla del guion van dos columnas mas, "abre" y "cierra". Titulo y miniatura: ver `CLAUDE.md`.

## Preguntas abiertas (regla fija)
Nunca cerrar una pregunta sin haber abierto antes otra. El espectador siempre espera al menos una respuesta.
- Orden en cada paso: abrir la pregunta nueva y despues responder la anterior.
- La primera se abre en el gancho. La pregunta central (que elegira el protagonista) sigue abierta hasta el climax.
- Se abren con hechos e imagenes (una marca, un objeto perdido, una hora limite), no con frases como "quedate hasta el final".
- Toda pregunta se responde con algo ya mostrado. Solo la ultima queda abierta: la contesta otro video (ver "Final sin aviso").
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
| Final abierto | Quien puso la misma estrella en otro billete? (se resuelve en otro video) | Que le queda: la estrella y la sonrisa |

## Magnetismo y porques (regla fija, pedida por el usuario tras el guion de Eva)
- Dar informacion no retiene: cada dato responde a una duda que el espectador ya tiene. Si nadie se lo preguntaba, primero se crea la duda o se quita el dato.
- Explicar el porque de cada cosa importante, pero abrir la curiosidad siguiente antes de dar la respuesta.
- Un iman para todo el video: en los primeros 30 s se promete un misterio personal y visible. En la mitad NO se responde: se refuerza con un dato nuevo que aumenta las ganas de saberlo. Se responde al final, justo antes del misterio que corta. Cuidado: a mitad del video tiene que pasar algo nuevo, no solo repetir la promesa.
- Un plazo que se ve avanzar (el sol, un reloj, algo que se borra) y que empeora en cada paso.
- El protagonista descubre los porques porque los necesita para salvarse; no los recita el narrador.
- El peligro sigue vivo hasta el ultimo climax: si se resuelve antes, el resto sobra.

## Final sin aviso (regla fija)
El espectador no debe notar que el video se acaba.
- Orden: climax, respuesta a la pregunta del titulo, hecho nuevo que abre otro misterio, corte.
- El misterio nuevo ocupa los ultimos 5-10 segundos y se ve en pantalla: un objeto donde no deberia estar, una voz, una marca repetida, alguien que aparece.
- Cortar en el punto mas alto, sin explicar. La imagen y la musica mantienen la tension hasta el ultimo segundo.
- Prohibido: moraleja, resumen, despedida, "fin", "continuara", musica de cierre, fundido lento, confeti, pregunta directa al espectador o "escribelo abajo".
- Tiene que ser justo: la historia de este video queda resuelta. Lo que sigue abierto es algo nuevo, no una respuesta que se esconde.
- Antes de producir, anotar el misterio y su respuesta en `skills/misterios.md`. El video que lo resuelve abre otro.
- Cada video se entiende solo; quien vio el anterior recibe ademas la respuesta.
- La pregunta para comentarios va en la descripcion y el comentario fijado; el enlace al otro video, en la pantalla final o en el comentario cuando exista.

## Cartel de suscripcion (regla fija)
- Solo un cartel en pantalla. Nunca se dice en voz alta ni interrumpe la historia.
- Dura 3 s y sale una vez por video, entre el 30 y el 60 % de la duracion, justo despues de una sorpresa o un momento divertido. Nunca al final (avisaria del cierre) ni en un momento emotivo.
- Pequeno y en una esquina: no tapa caras, subtitulos ni titulos. En vertical, por encima de los botones de la app.
- YouTube: "SUSCRIBETE". Instagram: "SIGUEME".
- En el motor de Stickman: `SUSCRIBE=(parte,'palabra',n)` en `historia.py`; `SUSCRIBE_OP=dict(txt='SIGUEME',hecho='SIGUIENDO')` cambia el texto (tambien `x`, `y`, `tam`), con tildes. En otros estilos, imitar `cartelSub` de `motor.js`.

## Historias de Elena y Jesus
Mismas reglas, con dialogo entre personajes en lugar de narracion en segunda persona.
1. Gancho: una situacion extraordinaria y un dilema de Elena, visibles en los primeros segundos.
2. Eleccion: dos caminos claros y opuestos. Elena decide, muchas veces mal al principio.
3. Consecuencias: cada escena agranda la anterior y abre una pregunta antes de cerrar otra.
4. Relacion: alguien a quien Elena puede perder, ayudar o perdonar.
5. Pista: un objeto, una hora o una frase repetida que despues cambia de sentido.
6. Climax: Jesus no lo resuelve por ella. Le hace una pregunta o le muestra algo, y Elena elige.
7. Respuesta: se contesta la pregunta del titulo. Aqui, dentro de la escena, va el versiculo o la ensenanza, en una frase.
8. Final abierto: un hecho nuevo destapa otro misterio y el video corta. Nunca terminar con el versiculo, la moraleja ni "comparte".

Respeto:
- El misterio es de la historia (quien, que, por que), nunca de la fe: la esperanza y el mensaje quedan completos en cada video.
- Sin culpa ni miedo para retener ("si no ves el siguiente...", "Dios te castigara").
- Versiculos con cita y texto comprobados. El dialogo inventado de Jesus no se presenta como cita biblica.
- Humor respetuoso, sin burla. El diseno de los personajes no cambia.

Reels de 10 a 60 s: una pregunta central, una secundaria como maximo y un final abierto de 2-3 segundos.

Ejemplo de cadena:

| Paso | Abre | Cierra |
|---|---|---|
| Gancho: Elena tiene una sola moneda y un anciano se la pide | La dara? | - |
| Eleccion: dice que no | Por que el anciano sabe su nombre? | - |
| Consecuencia: pierde el autobus y vuelve a verlo | A quien esperaba? | Por que sabia su nombre: conocia a su madre |
| Climax: Jesus pregunta "cuanto vale lo que guardas?" | Que pasa si se queda sin nada? | La da |
| Respuesta | Que hay dentro del sobre que deja el anciano? | Que pasa: alguien le devuelve el gesto |
| Final abierto: en el sobre hay una foto de Elena de nina con un desconocido | Quien es? (se resuelve en otro video) | - |

Antes de animar y antes de publicar: pasar la revision con agentes de `skills/revision-retencion.md`.
