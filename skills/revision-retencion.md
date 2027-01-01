# Revision con agentes (obligatoria en todos los videos, largos y shorts, de cualquier estilo)

El usuario lo pidio como rutina fija: lanzar los agentes en cada paso sin volver a preguntar. Ningun video se publica sin pasarla.

## Pasos
| Paso | Quien revisa | Que decide |
|---|---|---|
| 1. Idea y titulo | Impaciente, grunon, guionista | Si la pregunta da curiosidad y si se puede cumplir |
| 2. Guion (antes de la voz) | Impaciente, dormilon, esceptico, creyente, guionista, verificador | Donde se irian, que se repite, citas biblicas y datos exactos |
| 3. Voz | Medicion automatica y oido del usuario | Texto exacto palabra por palabra, pausas, volumen |
| 4. Escenas (antes de crear el video entero) | Editor, control de calidad | Encuadres, caras tapadas, textos cortados o mal escritos, variedad |
| 5. Video terminado | Las ocho personas, editor, guionista, control de calidad, verificador | Si se publica o se corrige |
| 6. Titulo, miniatura y descripcion | Impaciente, optimista, grunon, control de calidad | Si se entiende en pequeno, si no revela el giro, ortografia |
| 7. Despues de publicar | Datos reales a las 48 h y a los 7 dias | En que acertaron y que regla cambia |

## Papeles
- Publico de prueba: ocho personas con caracter y estado de animo distintos, en `.claude/agents/publico-*.md`: impaciente, dormilon, optimista, grunon, distraido (sin sonido), emotiva, esceptico (no creyente) y creyente.
- Editor: ritmo, tomas largas, encuadres repetidos, momentos planos o cargados, legibilidad en movil.
- Guionista: que pregunta esta abierta en cada momento, donde se adivina, que esta en juego. Compara con `guion.md`.
- Control de calidad: ortografia en pantalla, caras tapadas, textos cortados, diseno de personajes, negros o congelados.
- Verificador: citas biblicas y datos; coherencia con los otros videos y con `misterios.md`.

En paralelo, solo lectura, sin ver el informe de los demas y con todo el material. Las personas responden con el formato de su ficha; los demas, en menos de 450 palabras: hasta 5 problemas (minuto, motivo comprobado, gravedad, confianza, arreglo), 3 aciertos y un solo cambio.

Material: `python3 video-stickman/agresivo/revision.py CARPETA VIDEO.mp4`.

Si la sesion no reconoce los tipos `publico-*`, lanzar un agente general que lea su ficha y la siga.
Como leer al publico: que cada uno se queje de lo suyo es normal. No intentar contentar a todos: se arregla lo que echa a dos o mas, y se conserva lo que engancha a personas muy distintas.

## Que impide publicar
- Cualquier error comprobado: falta de ortografia, cita biblica o dato incorrecto, cara tapada, texto cortado, voz desfasada, negro o congelado no buscado, personaje cambiado.
- Un riesgo de abandono alto que senalen dos agentes o mas.

Antes de corregir se comprueba el aviso: los agentes tambien se equivocan. Se corrige y se vuelve a revisar solo lo cambiado, hasta dos rondas. Si algo sigue sin resolverse, se le explica al usuario y decide el usuario.
Superada la revision, se ensena al usuario un resumen corto (problemas, arreglos, lo pendiente) y se publica solo con su si. Si un paso no se pudo revisar, se dice.

## Shorts
Mismos pasos. Ademas: el primer cuadro ya muestra el conflicto, algo cambia en los 2 primeros segundos, no hay presentacion, nada importante bajo los botones de la app (abajo y a la derecha), y el final invita a repetir.

## Limites
Es una prediccion: nunca inventar porcentajes de retencion. Los agentes no oyen el audio, por eso el usuario escucha siempre antes de publicar.

## Reglas en prueba (salen de «El cuaderno», sin confirmar con datos)
- Antes del segundo 20 se sabe que puede perder el protagonista y cuando.
- Maximo dos episodios con el mismo molde; el siguiente se rompe y empeora la situacion.
- El primer fotograma ya muestra al protagonista y el objeto del misterio.
- El mismo encuadre, como mucho dos veces. En lo emotivo, menos golpes pero no menos planos.
- Un solo texto que leer a la vez. La frase mas importante, grande y sola en pantalla (hay quien lo ve sin sonido).
- Si se prometen unos brazos abiertos, se ve el abrazo.
- El protagonista dice con sus palabras por que decide.
- El cartel de suscripcion, lejos de la palabra religiosa clave: junto a ella parece captacion.

## Predicciones para comprobar: «El cuaderno» (video fFbRvc0CB8Q)
| Minuto | Que se espera | Agentes |
|---|---|---|
| 0:12-0:27 | Bajada: se explica el cuaderno sin nada en juego | guionista, editor |
| 0:51-1:38 | Bajada mas fuerte: recuerdos con el mismo molde | los tres |
| 2:09-2:19 | Salida de no creyentes en «Evangelista» | espectador |
| 3:42-3:58 | Bajada: carta y cita a la vez | los tres |
| 4:30-5:01 | Salida por sensacion de final | los tres |
| 2:22-3:24 y 5:01-5:24 | Se mantiene | los tres |

## Publico de prueba: «El cuaderno»
Las ocho personas harian clic. Se fue la impaciente (1:38) y se durmio el dormilon (1:34).
- Mateo parece un ladron con pasamontanas (4:04, 4:10, 5:02): seis de ocho. Corregir antes de su video: cara visible, barba clara y corta, gorro y bufanda.
- La carta compite con la cita (3:42): cinco de ocho.
- Recuerdos con el mismo molde: tres de ocho.
- Gusto a caracteres opuestos: «Que el no se entere», Ramona dormida, don Anselmo, «lo abrazo igual», «Ya no te tiembla la voz» y el corte en «Mateo».

## Publico de prueba: «¿Volverias a casa despues de 5 años?» (primera version, antes de corregir)
Las ocho personas harian clic y lo vieron entero. Lo mejor para siete de ocho: el viejo sin voz que toca el timbre (3:43-3:53). Hipotesis, sin datos reales.
- Casi se van: impaciente en 2:11 (plato quieto), grunon en 2:37 y distraido en 2:30 (no se entendia si Tom conoce a Mateo); el dormilon cabecea en 1:24 y 4:08.
- Corregido: nombre del plato en pantalla 3 s, «el de la bici / el del cuaderno», «hace 1 semana», letra medio borrada, abrazo de cerca, sombra del comprador, pausa de 1,2 s tras la frase de Dios, sin efectos rotos sobre la cara del viejo.
- Regla nueva: al reutilizar una historia, revisar iconos y valores por defecto (salia un cuaderno que decia TOM) y que los recuerdos no muestren objetos del presente (cajas de mudanza).
