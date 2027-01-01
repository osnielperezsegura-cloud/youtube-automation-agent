---
name: ecc
description: Catalogo ECC (Everything Claude Code). Usar SOLO si el usuario pide ECC por su nombre o escribe /ecc; nunca por iniciativa propia.
---

# ECC bajo demanda

ECC completo cuesta unos 45.000 tokens por sesion. Por eso no esta instalado como plugin: se descarga al pedirlo y se lee solo lo necesario.

1. Buscar con una o dos palabras en ingles (el catalogo esta en ingles):
   `bash .claude/skills/ecc/ecc.sh buscar security`
2. Elegir la skill o el agente que mejor encaje. Como mucho dos. Si ninguno encaja, decirlo y seguir sin ECC.
3. Leer solo ese archivo, con la ruta que da el buscador, y aplicarlo a lo que pidio el usuario. Un agente se usa como guia: se sigue su contenido.
4. Decir al usuario que skill o agente se ha usado.

Limites:
- Las reglas de `CLAUDE.md` mandan sobre ECC, sobre todo en videos, guiones y Tom.
- No activar los hooks de ECC ni ejecutar sus instaladores: uno de sus hooks bloquea la creacion de archivos normales.
- Si una skill de ECC pide instalar algo, enviar datos fuera o usar una cuenta, preguntar antes al usuario.
- No copiar archivos de ECC al repositorio salvo que el usuario lo pida.
