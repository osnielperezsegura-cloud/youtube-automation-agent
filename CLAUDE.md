# Instrucciones

Todos los videos nuevos se hacen con este estilo de animacion (personajes 3D, globos, ropa u objetos que caen, tarjetas): seguir `skills/video-dialogo-3d/SKILL.md`. Usar otro estilo solo si el usuario lo pide.

Personaje Tom: no modificar su diseño. Seguir `personajes/tom/FICHA.md` y dibujarlo con `personajes/tom/tom.js`.

Regla para todos los videos, en cualquier estilo y siempre que sea posible:
- Motion graphics en modo agresivo: golpes de zoom, temblores, destellos, glitch, transiciones rapidas y textos que caen de golpe, cada uno en el segundo exacto de la palabra narrada.
- Subtitulos interactivos: grupos de hasta 3 palabras, la palabra que suena resaltada y saltando, palabras clave con color e icono. Nunca tapar caras ni pisarse entre si.
- Graficos mejorados: fondos con color, luz y profundidad, sombras, particulas y varios planos por escena. Nada de fondos planos o vacios.
- En momentos emotivos se baja la intensidad (menos golpes y sin bateria), sin quitar los subtitulos.

Titulos y miniaturas (todos los videos):
- Titulo: una pregunta, dilema o posibilidad que se quiera resolver, facil de imaginar («¿Y si pudieras...?»). Plantea la premisa, nunca cuenta el giro ni el final.
- Miniatura: el conflicto principal en una sola idea visual, con contraste claro (antes/despues, poco/mucho, miedo/valor, dos cifras o dos palabras). Pocos personajes, objetos y texto; caras visibles.
- Titulo y miniatura se complementan: no repiten la misma frase ni revelan el giro.
- El video muestra pronto el conflicto prometido, aumenta las consecuencias y responde a la pregunta del titulo antes de abrir la interrogante final.
- Es una hipotesis: comprobarla con CTR y retencion del canal.

Guiones con historia (Tom/Stickman y Elena y Jesus, desde el siguiente a «La llamada»): seguir `skills/guion.md`.
- Nunca cerrar una pregunta sin haber abierto antes otra.
- No avisar de que llega el final: sin moraleja, resumen, despedida, musica de cierre, confeti ni «escribelo abajo» en pantalla.
- Primero se responde la pregunta del titulo; despues, en los ultimos segundos, un hecho nuevo abre un misterio y el video corta en el punto mas alto.
- Ese misterio se resuelve en otro video. Anotarlo en `skills/misterios.md` con su respuesta ya decidida, para no prometer algo sin solucion.
- La suscripcion va solo como cartel mudo en pantalla (3 s, a mitad del video tras una sorpresa, en una esquina); nunca hablada ni al final.
- Cada video se entiende sin haber visto los otros. La pregunta al espectador va en la descripcion y el comentario fijado.

Revision con agentes (todos los videos, largos y shorts, de cualquier estilo): seguir `skills/revision-retencion.md`.
- El usuario lo pidio como rutina fija: lanzar los agentes en cada paso (idea, guion, escenas, video terminado, titulo y miniatura) sin volver a preguntarlo.
- No publicar con errores comprobados ni con un riesgo alto senalado por dos agentes o mas: corregir y volver a revisar.
- Publicar solo despues de ensenar el resumen de la revision y de que el usuario diga que si.
- A las 48 h y a los 7 dias, comparar con la retencion real y corregir las reglas.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, use the graph before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. For a precise structural lookup, run a terse `file:line` command — `graphify def NAME`, `graphify callers NAME` / `graphify callees NAME` (add `--depth 3` for callers of callers), `graphify chain FROM TO`, `graphify importers FILE`, `graphify tests NAME`, or `graphify outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. Use `graphify query "<question>"` for a broad question about how a feature spans files. Read raw files only for the lines these commands point to. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.
