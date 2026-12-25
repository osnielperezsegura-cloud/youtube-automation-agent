// Exporta salida/casa.glb desde el visor, y toma capturas de prueba.
import { createRequire } from 'module';
import { writeFileSync } from 'fs';
import path from 'path';
const { chromium } = createRequire(import.meta.url)('playwright');
const nav = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await nav.newPage({ viewport: { width: 420, height: 800 } });
p.on('pageerror', e => { console.error(e.message); process.exitCode = 1; });
await p.goto('file://' + path.resolve('salida/casa-3d.html'));
writeFileSync('salida/casa.glb', Buffer.from(await p.evaluate(() => window.exportarGLB()), 'base64'));
await p.waitForTimeout(1500); await p.screenshot({ path: 'salida/v1.png' });
await p.selectOption('#lugar', 'Sala'); await p.waitForTimeout(1500); await p.screenshot({ path: 'salida/v2.png' });
const z = () => p.evaluate(() => window.probar.cam.position.toArray());
const a = await z(); await p.keyboard.down('w'); await p.waitForTimeout(6000); await p.keyboard.up('w');
console.log('camina', a, await z()); await p.click('#fuera'); await p.waitForTimeout(500);
await nav.close();
