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

## Flujo
1. Guion en tabla (tiempo, quien, texto, en pantalla) y pedir aprobacion.
2. Antes de gastar creditos en imagenes o voz, decir el costo y esperar el si.
3. Revisar fotogramas y audio antes de entregar.
