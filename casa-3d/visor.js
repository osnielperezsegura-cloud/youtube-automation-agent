// Visor interactivo: girar con el dedo o el raton, acercar con pellizco o rueda.
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFExporter } from 'three/addons/exporters/GLTFExporter.js';
import { crearCasa, luces, DURACION } from './casa.js';

const r = new THREE.WebGLRenderer({ antialias: true });
r.setPixelRatio(Math.min(devicePixelRatio, 2)); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(r.domElement);
const escena = new THREE.Scene(); luces(escena);
const c = crearCasa(); escena.add(c.casa);
const cam = new THREE.PerspectiveCamera(35, 1, 0.1, 200);
const ctl = new OrbitControls(cam, r.domElement); ctl.enableDamping = true; ctl.maxPolarAngle = 1.5;
const lejos = () => Math.max(1, 1.0 / cam.aspect);
const vista = (x, y, z) => { cam.position.set(x, y, z).multiplyScalar(lejos()); ctl.target.set(0, 0, 0); ctl.update(); };
const medir = () => { r.setSize(innerWidth, innerHeight); cam.aspect = innerWidth / innerHeight; cam.updateProjectionMatrix(); };
addEventListener('resize', medir); medir(); vista(8, 21, 19);

let inicio = null;
// ---------- caminar por dentro ----------
const P = (px, py) => new THREE.Vector3((px - 629) / 100, 1.55, (py - 816) / 100);
const lugares = { Entrada: [-60, 447, 518, 447], Sala: [180, 470, 440, 200], Cocina: [450, 720, 180, 960], Pasillo: [420, 985, 1185, 985],
  'Cuarto 1': [570, 440, 900, 220], 'Cuarto 2': [600, 780, 880, 590], 'Cuarto 3': [400, 1160, 170, 1300],
  'Cuarto 4': [650, 1150, 550, 1430], 'Cuarto 5': [940, 1160, 1110, 1430], 'Baño': [1080, 860, 1060, 550], Lavadora: [1140, 340, 1000, 170] };
let dentro = false, yaw = 0, pitch = 0, cajas = [];
const tecla = {}, sel = document.getElementById('lugar'), flechas = document.getElementById('flechas');
for (const n of Object.keys(lugares)) sel.add(new Option(n, n));
function ir(n) {
  if (!dentro) {
    dentro = true; inicio = null; estado.techo = true; aplicar();
    cajas = c.items.filter(i => i.tipo === 'pared' || (i.tipo === 'cae' && !i.puerta)).map(i => new THREE.Box3().setFromObject(i.obj))
      .filter(b => b.max.y > 0.1).map(b => b.expandByVector(new THREE.Vector3(0.14, 0, 0.14)));
  }
  document.body.classList.add('dentro'); escena.getObjectByName('cielo').intensity = 3.4;
  const [x, y, mx, my] = lugares[n]; cam.position.copy(P(x, y));
  yaw = Math.atan2(-(mx - x), -(my - y)); pitch = -0.12; ctl.enabled = false; cam.fov = 70; cam.updateProjectionMatrix();
  flechas.style.display = 'grid';
}
function salir() {
  if (!dentro) return;
  document.body.classList.remove('dentro'); escena.getObjectByName('cielo').intensity = 1.5;
  dentro = false; sel.value = ''; estado.techo = false; ctl.enabled = true; cam.fov = 35; cam.updateProjectionMatrix();
  flechas.style.display = 'none'; vista(8, 21, 19); aplicar();
}
sel.onchange = () => sel.value ? ir(sel.value) : salir();
document.getElementById('fuera').onclick = salir;
addEventListener('keydown', e => { tecla[e.key.toLowerCase()] = true; }); addEventListener('keyup', e => { tecla[e.key.toLowerCase()] = false; });
addEventListener('blur', () => { for (const k in tecla) tecla[k] = false; });
for (const b of flechas.children) {
  b.onpointerdown = e => { e.preventDefault(); b.setPointerCapture(e.pointerId); tecla[b.dataset.t] = true; };
  b.onpointerup = b.onpointercancel = () => { tecla[b.dataset.t] = false; };
}
let arrastre = null;
r.domElement.addEventListener('pointerdown', e => { arrastre = [e.clientX, e.clientY]; });
addEventListener('pointerup', () => { arrastre = null; });
addEventListener('pointermove', e => {
  if (!dentro || !arrastre) return;
  yaw += (e.clientX - arrastre[0]) * 0.005; pitch = Math.max(-1.3, Math.min(1.3, pitch + (e.clientY - arrastre[1]) * 0.004));
  arrastre = [e.clientX, e.clientY];
});
const choca = (x, z) => cajas.some(b => x > b.min.x && x < b.max.x && z > b.min.z && z < b.max.z);
function caminar(dt) {
  const f = (tecla.w || tecla.arrowup ? 1 : 0) - (tecla.s || tecla.arrowdown ? 1 : 0);
  const l = (tecla.d ? 1 : 0) - (tecla.a ? 1 : 0);
  yaw += ((tecla.arrowleft ? 1 : 0) - (tecla.arrowright ? 1 : 0)) * 1.6 * dt;
  const v = 2 * dt, q = cam.position, libre = choca(q.x, q.z);
  const nx = q.x + (-Math.sin(yaw) * f + Math.cos(yaw) * l) * v, nz = q.z + (-Math.cos(yaw) * f - Math.sin(yaw) * l) * v;
  if (libre || !choca(nx, q.z)) q.x = nx;
  if (libre || !choca(q.x, nz)) q.z = nz;
  cam.rotation.set(pitch, yaw, 0, 'YXZ');
}

const estado = { techo: false, altas: false, nombres: true };
function aplicar() {
  c.construir(DURACION);
  c.paredes.scale.y = estado.altas || estado.techo ? 1 : 0.46;
  for (const it of c.items) if (it.tipo === 'dintel') it.obj.visible = c.paredes.scale.y === 1;
  c.techo.visible = estado.techo; c.techo.position.y = 0; c.etiquetas.visible = estado.nombres && !estado.techo;
  for (const b of document.querySelectorAll('[data-k]')) b.classList.toggle('on', estado[b.dataset.k]);
}
for (const b of document.querySelectorAll('[data-k]')) b.onclick = () => { salir(); inicio = null; estado[b.dataset.k] = !estado[b.dataset.k]; aplicar(); };
document.getElementById('plano').onclick = () => { salir(); vista(0, 30, 0.01); };
document.getElementById('play').onclick = () => { salir(); inicio = performance.now(); vista(6, 24, 22); };
window.exportarGLB = () => new Promise((ok, mal) => {
  c.construir(DURACION); c.paredes.scale.y = 1; c.techo.visible = true; c.techo.position.y = 0; c.etiquetas.visible = false;
  for (const it of c.items) it.obj.visible = true;
  new GLTFExporter().parse(c.casa, buf => {
    let s = ''; const u = new Uint8Array(buf);
    for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode(...u.subarray(i, i + 32768));
    aplicar(); ok(btoa(s));
  }, mal, { binary: true, onlyVisible: true });
});
aplicar(); window.probar = { ir, cam, tecla };
let antes = performance.now();
r.setAnimationLoop(() => {
  const ya = performance.now(), dt = Math.min(0.05, (ya - antes) / 1000); antes = ya;
  if (inicio !== null) {
    const s = (performance.now() - inicio) / 1000;
    if (s >= DURACION) { inicio = null; aplicar(); } else c.construir(s);
  }
  if (dentro) caminar(dt); else ctl.update();
  r.render(escena, cam);
});
