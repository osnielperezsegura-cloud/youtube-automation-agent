// Genera salida/casa-3d.html (visor en un solo archivo).
// Uso: npm i three esbuild playwright; node build.mjs && node exportar.mjs && python blender_casa.py
import { build } from 'esbuild';
import { mkdirSync, writeFileSync } from 'fs';
mkdirSync('salida', { recursive: true });
const js = async f => (await build({ entryPoints: [f], bundle: true, minify: true, format: 'iife', write: false,
  nodePaths: [process.env.NODE_PATH || 'node_modules'] })).outputFiles[0].text.replaceAll('</script', '<\\/script');
const base = '<!DOCTYPE html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Casa 3D</title>';
writeFileSync('salida/casa-3d.html', base + `<style>body{margin:0;overflow:hidden;font-family:sans-serif;background:#1b2440}canvas{display:block}
nav{position:fixed;left:0;right:0;bottom:12px;display:flex;gap:8px;justify-content:center;flex-wrap:wrap}
.dentro nav button:not(#fuera),nav #fuera{display:none}.dentro nav #fuera{display:block}#flechas{display:none;position:fixed;right:14px;bottom:75px;grid-template-columns:repeat(3,54px);gap:6px}#flechas button{height:54px;padding:0;font-size:20px;opacity:.85;touch-action:none;user-select:none;-webkit-user-select:none}canvas{touch-action:none}
select{border:0;border-radius:20px;padding:10px;font-size:14px;font-weight:700;background:#8fe0b0;color:#1d2433}button{border:0;border-radius:20px;padding:10px 15px;font-size:14px;font-weight:700;background:#fff;color:#1d2433}button.on{background:#ffc94d}</style>
<body><div id="flechas"><button data-t="arrowleft" aria-label="Girar a la izquierda">↺</button><button data-t="w" aria-label="Avanzar">▲</button><button data-t="arrowright" aria-label="Girar a la derecha">↻</button><button data-t="a" aria-label="Izquierda">◀</button><button data-t="s" aria-label="Retroceder">▼</button><button data-t="d" aria-label="Derecha">▶</button></div>
<nav><select id="lugar" aria-label="Entrar a la casa"><option value="">🚶 Entrar a…</option></select><button id="fuera">Ver por fuera</button><button data-k="techo">Techo</button><button data-k="altas">Paredes altas</button><button data-k="nombres">Nombres</button>
<button id="plano">Vista de plano</button><button id="play">▶ Construir</button></nav><script>${await js('visor.js')}</script>`);
