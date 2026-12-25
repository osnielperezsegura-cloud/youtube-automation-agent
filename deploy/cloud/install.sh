#!/usr/bin/env bash
# Instalador del agente de YouTube en un servidor Ubuntu/Debian (por ejemplo Oracle Cloud Always Free).
# Uso:  curl -fsSL <url-raw-de-este-archivo> | sudo bash
#       o:  sudo bash install.sh
# Variables opcionales: REPO_URL, BRANCH, APP_DIR, GEMINI_API_KEY, CHANNEL_NAME, FREELLMAPI (1 = instalar)
set -euo pipefail

REPO_URL="${REPO_URL:-https://github.com/osnielperezsegura-cloud/youtube-automation-agent.git}"
BRANCH="${BRANCH:-claude/awesome-babbage-khrlvm}"
APP_DIR="${APP_DIR:-/opt/youtube-automation-agent}"
CHANNEL_NAME="${CHANNEL_NAME:-Mensajes de Dios para tu día a día}"

if [ "$(id -u)" -ne 0 ]; then
  echo "Ejecuta este script con sudo (como administrador)." >&2
  exit 1
fi

echo "==> 1/5 Instalando Docker y Git"
export DEBIAN_FRONTEND=noninteractive
apt-get update -y
apt-get install -y ca-certificates curl git openssl
if ! command -v docker >/dev/null 2>&1; then
  curl -fsSL https://get.docker.com | sh
fi
systemctl enable --now docker

echo "==> 2/5 Creando memoria de intercambio (swap) de 4 GB si no existe"
if ! swapon --show | grep -q .; then
  fallocate -l 4G /swapfile
  chmod 600 /swapfile
  mkswap /swapfile
  swapon /swapfile
  grep -q '/swapfile' /etc/fstab || echo '/swapfile none swap sw 0 0' >> /etc/fstab
fi

echo "==> 3/5 Descargando el proyecto en $APP_DIR (rama $BRANCH)"
if [ -d "$APP_DIR/.git" ]; then
  git -C "$APP_DIR" fetch origin "$BRANCH"
  git -C "$APP_DIR" checkout "$BRANCH"
  git -C "$APP_DIR" pull --ff-only origin "$BRANCH"
else
  git clone --branch "$BRANCH" "$REPO_URL" "$APP_DIR"
fi
cd "$APP_DIR"

echo "==> 4/5 Preparando configuración (.env)"
if [ ! -f .env ]; then
  API_KEY_VALUE="$(openssl rand -hex 24)"
  cat > .env <<ENV
# El panel solo se abre en el propio servidor (127.0.0.1). Se accede con un túnel SSH.
BIND_HOST=127.0.0.1
PORT=3456
API_KEY=${API_KEY_VALUE}
ALLOW_UNAUTHENTICATED_NETWORK=0
CHANNEL_NAME=${CHANNEL_NAME}
VIDEO_PROVIDER=slideshow
VIDEO_MOTION_EFFECT=kenburns
GEMINI_API_KEY=${GEMINI_API_KEY:-}
ENV
  chmod 600 .env
  echo "   Se creó .env con una API_KEY generada. Guárdala: $API_KEY_VALUE"
else
  echo "   .env ya existe; no se modifica."
fi
mkdir -p data config logs uploads

# Opcional: FreeLLMAPI. Solo lo instala; no cambia el proveedor de IA del agente.
if [ "${FREELLMAPI:-0}" = "1" ]; then
  if ! grep -q '^  freellmapi:' docker-compose.yml; then
    echo "La rama $BRANCH no incluye FreeLLMAPI. Vuelve a ejecutar indicando la rama correcta en BRANCH." >&2
    exit 1
  fi
  [ -z "$(tail -c1 .env)" ] || echo >> .env
  # La clave cifra las claves de proveedores guardadas: se genera una sola vez.
  if ! grep -q '^FREELLMAPI_ENCRYPTION_KEY=.' .env; then
    echo "FREELLMAPI_ENCRYPTION_KEY=$(openssl rand -hex 32)" >> .env
  fi
  if ! grep -q '^COMPOSE_PROFILES=' .env; then
    echo "COMPOSE_PROFILES=freellm" >> .env
  elif ! grep -Eq '^COMPOSE_PROFILES=(.*,)?freellm(,|$)' .env; then
    sed -i -E 's/^COMPOSE_PROFILES=(.+)$/COMPOSE_PROFILES=\1,freellm/; s/^COMPOSE_PROFILES=$/COMPOSE_PROFILES=freellm/' .env
  fi
fi

echo "==> 5/5 Construyendo y arrancando (tarda varios minutos la primera vez)"
docker compose up -d --build

echo
echo "Listo. Comprueba el estado con:  docker compose -f $APP_DIR/docker-compose.yml ps"
echo "Ver registros:                   docker compose -f $APP_DIR/docker-compose.yml logs -f"
echo "Siguiente paso: abre un túnel SSH desde tu computadora o celular y entra a http://localhost:3456"
