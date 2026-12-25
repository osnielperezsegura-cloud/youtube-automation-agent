# Guía: ejecutar el agente en la nube, gratis

Esta guía instala el agente en un servidor virtual siempre encendido. Está pensada para Oracle Cloud "Always Free",
pero sirve en cualquier Ubuntu/Debian con Docker. Las condiciones del plan gratuito cambian: compruébalas en el sitio del proveedor.

## Qué necesitas antes
1. Una cuenta en un proveedor con servidor gratuito (Oracle Cloud ofrece "Always Free"; pide tarjeta solo para verificar identidad).
2. Una clave gratuita de Gemini: https://aistudio.google.com/apikey
3. Un cliente OAuth de YouTube (tipo **Aplicación de escritorio**) en Google Cloud Console, con **YouTube Data API v3** y
   **YouTube Analytics API** habilitadas. En modo prueba, agrega tu correo como usuario de prueba.

## Paso 1. Crear el servidor
- Imagen: Ubuntu 22.04 o 24.04. Recomendado: 2 núcleos y 8 GB de RAM o más (el renderizado de video consume memoria).
- Descarga la llave SSH que te entregue el proveedor y guárdala.
- No abras el puerto 3456 al público. El panel se usa por túnel SSH (Paso 4).

## Paso 2. Instalar
Conéctate por SSH y ejecuta:

```bash
git clone --branch claude/awesome-babbage-khrlvm https://github.com/osnielperezsegura-cloud/youtube-automation-agent.git
cd youtube-automation-agent
sudo GEMINI_API_KEY="tu-clave-de-gemini" bash deploy/cloud/install.sh
```

El script instala Docker, crea memoria de intercambio, genera una `API_KEY` para el panel y arranca el agente.
Guarda la `API_KEY` que muestra al final (también queda en `/opt/youtube-automation-agent/.env`).

## Paso 3. Autorizar tu canal de YouTube (una sola vez)
La autorización necesita un navegador, así que se hace en tu computadora y luego se copia al servidor:

```bash
git clone --branch claude/awesome-babbage-khrlvm https://github.com/osnielperezsegura-cloud/youtube-automation-agent.git
cd youtube-automation-agent && npm ci && npm run walkthrough
```
Ingresa el Client ID y el Client Secret, e inicia sesión con la cuenta dueña del canal. Se crean
`config/credentials.json` y `config/tokens.json`. Cópialos al servidor:

```bash
scp -i tu-llave.pem config/credentials.json config/tokens.json usuario@IP_DEL_SERVIDOR:/opt/youtube-automation-agent/config/
ssh -i tu-llave.pem usuario@IP_DEL_SERVIDOR "cd /opt/youtube-automation-agent && sudo docker compose restart"
```
Esos archivos dan acceso a tu canal. No los subas a GitHub ni los compartas.

## Paso 4. Abrir el panel
Desde tu computadora:

```bash
ssh -i tu-llave.pem -L 3456:127.0.0.1:3456 usuario@IP_DEL_SERVIDOR
```
Con el túnel abierto, entra a http://localhost:3456 y configura en **Channel setup** la API_KEY, la voz en español,
el estilo y la revisión manual.

## Paso 5. Comprobar y probar
1. En **Readiness**, ejecuta **Run verified check**.
2. Crea un video de prueba corto y revísalo en **Pipeline**.
3. Mantén la **aprobación manual** activada hasta que confíes en la calidad. Un video solo se programa cuando pulsas **Approve & schedule**.

## Opcional: FreeLLMAPI (planes gratuitos de varios proveedores)
[FreeLLMAPI](https://github.com/tashfeenahmed/freellmapi) es un proyecto de terceros que reúne los planes gratuitos de
varios proveedores de IA en una sola API. Su autor lo describe como experimental, no para producción, y las condiciones
de cada proveedor siguen aplicando. Instalarlo no cambia el proveedor que usa el agente.

1. En el servidor, instálalo (mientras esta opción no esté en la rama principal, hay que indicar la rama). Desde la carpeta
   que clonaste en el Paso 2:

   ```bash
   git fetch origin claude/festive-shannon-5h3f7b
   git checkout claude/festive-shannon-5h3f7b
   sudo FREELLMAPI=1 BRANCH=claude/festive-shannon-5h3f7b bash deploy/cloud/install.sh
   ```

   Usa el mismo `BRANCH=...` en las siguientes actualizaciones; sin él, el instalador vuelve a la rama anterior.
2. Desde tu computadora, abre el túnel a los dos paneles:

   ```bash
   ssh -i tu-llave.pem -L 3456:127.0.0.1:3456 -L 3001:127.0.0.1:3001 usuario@IP_DEL_SERVIDOR
   ```
3. Entra a http://localhost:3001 y crea tu cuenta. Si pide un código de configuración, búscalo en el servidor con
   `cd /opt/youtube-automation-agent && sudo docker compose logs freellmapi`.
4. En **Keys**, agrega las claves de tus proveedores y copia la **clave unificada**.
5. Para que el agente lo use, agrega al archivo `/opt/youtube-automation-agent/.env`:

   ```
   LOCAL_LLM_BASE_URL=http://freellmapi:3001/v1
   LOCAL_LLM_API_KEY=tu-clave-unificada
   LOCAL_LLM_MODEL=auto
   ```
   y aplica el cambio con `cd /opt/youtube-automation-agent && sudo docker compose up -d`.

Con `LOCAL_LLM_BASE_URL` definido, el agente usa FreeLLMAPI para los textos en lugar de Gemini. Tienen prioridad sobre él
las claves de OpenAI, OpenRouter y otros proveedores de `.env`, y el proveedor guardado en `config/credentials.json`.
Para volver atrás, borra esas tres líneas y ejecuta de nuevo `sudo docker compose up -d`.

## Mantenimiento
- Estado: `sudo docker compose -f /opt/youtube-automation-agent/docker-compose.yml ps`
- Registros: `sudo docker compose -f /opt/youtube-automation-agent/docker-compose.yml logs -f`
- Actualizar: vuelve a ejecutar `sudo bash deploy/cloud/install.sh`.
- Copias de seguridad: las carpetas `data/` y `config/` contienen todo.

## Límites a tener en cuenta
- La capa gratuita de Gemini tiene límites diarios que pueden restringir cuántos videos salen por día.
- Si la app de Google está en modo "prueba", la autorización puede caducar cada 7 días; cambia la app a producción para evitarlo.
- El servidor del programador usa la hora del servidor.
