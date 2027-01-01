#!/bin/bash
# Prepara Graphify al abrir una sesion en la nube (el contenedor empieza vacio).
# Nunca bloquea la sesion: si algo falla, se trabaja sin el grafo.
[ "$CLAUDE_CODE_REMOTE" = "true" ] || exit 0
export PATH="$HOME/.local/bin:$PATH"
cd "$CLAUDE_PROJECT_DIR" || exit 0
if ! command -v graphify >/dev/null; then
  uv tool install -q graphifyy==0.9.139 >&2 || pipx install graphifyy==0.9.139 >&2 || exit 0
fi
graphify update . >/dev/null 2>&1
exit 0
