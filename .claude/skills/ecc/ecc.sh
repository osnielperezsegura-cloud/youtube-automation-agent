#!/bin/bash
# Descarga ECC (version fija) fuera del repositorio y busca en su catalogo.
# Uso: ecc.sh buscar <palabra> [palabra...]
set -euo pipefail
VERSION=v2.2.3
COMMIT=c05b2d6614f62f6db0047669aa4eefb223d478f9
DIR="${XDG_CACHE_HOME:-$HOME/.cache}/ecc-$VERSION"

if [ "${1:-}" != "buscar" ] || [ $# -lt 2 ]; then
  echo "Uso: ecc.sh buscar <palabra> [palabra...]" >&2; exit 2
fi
shift

if [ "$(git -C "$DIR" rev-parse HEAD 2>/dev/null || true)" != "$COMMIT" ]; then
  mkdir -p "$(dirname "$DIR")"
  TMP="$(mktemp -d "$DIR.XXXXXX")"
  trap 'rm -rf "$TMP"' EXIT
  git -c advice.detachedHead=false clone -q --depth 1 --branch "$VERSION" https://github.com/affaan-m/ECC.git "$TMP"
  if [ "$(git -C "$TMP" rev-parse HEAD)" != "$COMMIT" ]; then
    echo "La version descargada de ECC no es la esperada; no se usa." >&2; exit 1
  fi
  rm -rf "$DIR"; mv "$TMP" "$DIR"
fi

# Una linea por resultado: ruta y descripcion. Deben aparecer todas las palabras.
RES="$(for f in "$DIR"/skills/*/SKILL.md "$DIR"/agents/*.md; do
  desc="$(awk '/^---/{n++; next} n==1{if(/^description:/){d=1} else if(/^[A-Za-z_-]+:/){d=0} if(d)printf "%s ",$0} n>1{exit}' "$f" | cut -c1-220)"
  ok=1
  for w in "$@"; do grep -qiF -- "$w" <<<"$f $desc" || ok=0; done
  if [ $ok = 1 ]; then echo "${f} | ${desc#description: }"; fi
done)"
if [ -z "$RES" ]; then echo "Sin resultados para: $*"; exit 0; fi
sed -n '1,25p' <<<"$RES"
