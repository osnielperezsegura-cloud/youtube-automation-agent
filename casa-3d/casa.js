// Casa en 3D a partir del plano. Coordenadas en pixeles del plano (100 px = 1 m).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const X = px => (px - 629) / 100, Z = py => (py - 816) / 100;
export const ALTO = 2.6, DURACION = 26;
const T = 0.1; // grosor de pared

const mats = {};
const M = (c, extra = {}) => mats[c + JSON.stringify(extra)] ||=
  new THREE.MeshStandardMaterial({ name: 'm_' + c.toString(16).padStart(6, '0'), color: c, roughness: 0.75, ...extra });

function mesh(g, m, x, y, z, padre) {
  const o = new THREE.Mesh(g, m);
  o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; padre.add(o); return o;
}
const caja = (p, w, h, d, c, x, y, z, r = 0.02) =>
  mesh(new RoundedBoxGeometry(w, h, d, 2, Math.min(r, w / 2.1, h / 2.1, d / 2.1)), M(c), x, y + h / 2, z, p);
const cil = (p, r, h, c, x, y, z, r2 = r) =>
  mesh(new THREE.CylinderGeometry(r, r2, h, 24), M(c), x, y + h / 2, z, p);
const bola = (p, r, c, x, y, z) => mesh(new THREE.SphereGeometry(r, 16, 12), M(c), x, y, z, p);

export function crearCasa() {
  const casa = new THREE.Group();
  const items = [];   // {obj, t0, tipo}
  const paredes = new THREE.Group(), techo = new THREE.Group(), etiquetas = new THREE.Group();
  casa.add(paredes, techo, etiquetas);

  // ---------- terreno y pisos ----------
  const terreno = mesh(new THREE.BoxGeometry(17, 0.1, 20), M(0x7fa267, { roughness: 1 }), 0, -0.2, 0, casa);
  terreno.castShadow = false; terreno.name = 'terreno';
  const piso = (x1, y1, x2, y2, c, t0, sube = 0) => {
    const g = new THREE.Group(); casa.add(g);
    caja(g, (x2 - x1) / 100, 0.15, (y2 - y1) / 100, c, X((x1 + x2) / 2), -0.15 + sube, Z((y1 + y2) / 2), 0.002);
    items.push({ obj: g, t0, tipo: 'piso' });
  };
  const madera = 0xc89b6d, ceramica = 0xd9d2c3, azulejo = 0xaecbd3;
  [[73,125,518,520,0xd8b48a],[73,520,518,1070,ceramica],[518,906,1185,1070,ceramica],
   [518,125,965,517,madera],[518,517,965,906,madera],[965,125,1185,409,0xbfc3c6],[965,409,1185,906,azulejo],
   [73,1070,475,1507,madera],[475,1070,805,1507,0xbd8f62],[805,1070,1185,1507,madera]]
    .forEach((r, i) => piso(...r, 1.6 + i * 0.12));
  // linea punteada sala / cocina
  for (let px = 90; px < 510; px += 22) piso(px, 517, px + 11, 523, 0x55504a, 2.9, 0.004);

  // ---------- paredes con puertas ----------
  const CREMA = 0xf1eadb, FUERA = 0xf0dfc4;
  // eje 'h': pared en y=fijo, de a a b. puertas: [centro, bisagra, sentido de apertura]
  function pared(eje, fijo, a, b, puertas = [], exterior = false, t0 = 3) {
    const borde = exterior ? (eje === 'h' ? 5 : -5) : 0;   // esquinas sin caras superpuestas
    const alto = ALTO - (t0 - 3) * 0.004;                   // evita caras coplanares en los cruces
    a -= borde; b += borde;
    const col = exterior ? FUERA : CREMA;
    const tramo = (p, q, y0, y1, dintel) => {
      const L = (q - p) / 100, c = (p + q) / 2;
      const g = new THREE.Group(); paredes.add(g);
      const [w, d, x, z] = eje === 'h' ? [L, T, X(c), Z(fijo)] : [T, L, X(fijo), Z(c)];
      caja(g, w, y1 - y0, d, col, x, y0, z, 0.008);
      items.push({ obj: g, t0: dintel ? t0 + 0.9 : t0, tipo: dintel ? 'dintel' : 'pared' });
    };
    let ini = a;
    for (const [c, bis, sent] of [...puertas].sort((m, n) => m[0] - n[0])) {
      const h = 38;
      tramo(ini, c - h, 0, alto);
      tramo(c - h, c + h, 2.05, alto, true);
      ini = c + h;
      // hoja de la puerta, entreabierta como en el plano
      const eje0 = new THREE.Group(), ancho = 0.74, pos = c + bis * h;
      eje0.position.set(eje === 'h' ? X(pos) : X(fijo), 0, eje === 'h' ? Z(fijo) : Z(pos));
      const hoja = new THREE.Group(); eje0.add(hoja);
      const color = exterior ? 0x6e3f22 : 0x9a6a43;
      caja(hoja, ancho, 2.03, 0.05, color, ancho / 2, 0, 0);
      bola(hoja, 0.04, 0xd9b44a, ancho - 0.1, 1.0, 0.06); bola(hoja, 0.04, 0xd9b44a, ancho - 0.1, 1.0, -0.06);
      // direccion cerrada (hacia el otro lado del vano) y abierta (perpendicular)
      const cerr = eje === 'h' ? (bis < 0 ? 0 : Math.PI) : (bis < 0 ? -Math.PI / 2 : Math.PI / 2);
      const abre = eje === 'h' ? (sent > 0 ? -Math.PI / 2 : Math.PI / 2) : (sent > 0 ? 0 : Math.PI);
      let dif = Math.atan2(Math.sin(abre - cerr), Math.cos(abre - cerr));
      hoja.rotation.y = cerr + dif * 1.2;
      casa.add(eje0); items.push({ obj: eje0, t0: 4.6, tipo: 'cae', puerta: true });
    }
    tramo(ini, b, 0, alto);
  }
  pared('h', 125, 73, 1185, [], true, 3.0);
  pared('v', 73, 125, 1507, [[447, -1, 1]], true, 3.1);
  pared('v', 1185, 125, 1507, [[242, -1, 1]], true, 3.2);
  pared('h', 1507, 73, 1185, [], true, 3.3);
  pared('v', 518, 125, 906, [[439, -1, 1], [723, -1, 1]], false, 3.5);
  pared('v', 965, 125, 906, [], false, 3.6);
  pared('h', 517, 518, 965, [], false, 3.7);
  pared('h', 409, 965, 1185, [], false, 3.8);
  pared('h', 906, 518, 1185, [[755, -1, -1], [1072, -1, -1]], false, 3.9);
  pared('h', 1070, 73, 1185, [[405, 1, 1], [639, 1, 1], [964, 1, 1]], false, 4.0);
  pared('v', 475, 1070, 1507, [], false, 4.1);
  pared('v', 805, 1070, 1507, [], false, 4.2);

  // ---------- muebles ----------
  let t = 5.2;
  // cada mueble se dibuja en su rectangulo del plano; frente: 0=+z(abajo) 1=+x 2=-z 3=-x
  function mueble(x1, y1, x2, y2, frente, dibujar) {
    const g = new THREE.Group(); casa.add(g);
    g.position.set(X((x1 + x2) / 2), 0, Z((y1 + y2) / 2));
    const interior = new THREE.Group(); g.add(interior);
    interior.rotation.y = frente * Math.PI / 2;
    let w = (x2 - x1) / 100, d = (y2 - y1) / 100;
    if (frente % 2) [w, d] = [d, w];
    dibujar(interior, w, d);
    items.push({ obj: g, t0: t, tipo: 'cae' }); t += 0.17;
    return g;
  }
  const cama = color => (g, w, d) => {   // cabecera hacia -z
    caja(g, w, 0.28, d, 0x7a5236, 0, 0, 0);
    caja(g, w - 0.08, 0.22, d - 0.1, 0xf7f5f0, 0, 0.28, 0.02, 0.08);
    caja(g, w - 0.04, 0.08, d * 0.62, color, 0, 0.46, d * 0.17, 0.04);
    caja(g, w, 1.0, 0.09, 0x5f3d27, 0, 0, -d / 2 + 0.045);
    for (const s of [-1, 1]) caja(g, w * 0.38, 0.13, 0.34, 0xffffff, s * w * 0.23, 0.5, -d / 2 + 0.34, 0.06);
  };
  const comoda = (g, w, d) => {
    caja(g, w, 0.85, d, 0x8b5e3c, 0, 0, 0);
    for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) {
      const x = (j - 0.5) * w / 2;
      caja(g, w / 2 - 0.05, 0.22, 0.03, 0xa87850, x, 0.08 + i * 0.25, d / 2);
      caja(g, 0.12, 0.025, 0.02, 0xe0c374, x, 0.18 + i * 0.25, d / 2 + 0.025);
    }
  };
  const mesita = (g, w, d) => {
    caja(g, w, 0.55, d, 0x8b5e3c, 0, 0, 0);
    for (const y of [0.08, 0.31]) caja(g, w - 0.08, 0.18, 0.03, 0xa87850, 0, y, d / 2);
    cil(g, 0.05, 0.18, 0xd9b44a, 0, 0.55, 0); cil(g, 0.09, 0.16, 0xffe3a3, 0, 0.73, 0, 0.14);
  };
  const zapatero = (g, w, d) => {
    for (const y of [0.05, 0.3]) caja(g, w - 0.06, 0.04, d - 0.01, 0x6d4a31, 0, y, 0);
    for (const s of [-1, 1]) caja(g, 0.04, 0.45, d, 0x6d4a31, s * (w / 2 - 0.02), 0, 0);
    [0xc0392b, 0x2c3e50, 0xe0a030].forEach((c, i) => [-1, 1].forEach(s =>
      caja(g, 0.09, 0.09, d * 0.75, c, (i - 1) * w * 0.3 + s * 0.06, 0.34, 0, 0.04)));
  };
  const tele = (g, w, d) => {   // pantalla hacia +z
    caja(g, w, 0.45, d, 0x4b3326, 0, 0, 0);
    caja(g, 0.25, 0.08, 0.12, 0x222222, 0, 0.45, 0);
    caja(g, w * 0.82, 0.55, 0.05, 0x151515, 0, 0.53, 0);
    caja(g, w * 0.82 - 0.06, 0.49, 0.01, 0x3f6f96, 0, 0.56, 0.03, 0.002);
  };
  const planta = (g) => {
    cil(g, 0.13, 0.28, 0xb5603a, 0, 0, 0, 0.09);
    for (let i = 0; i < 9; i++) bola(g, 0.11, i % 2 ? 0x3e7d3a : 0x56a04a,
      Math.cos(i * 2.4) * 0.12, 0.38 + (i % 3) * 0.1, Math.sin(i * 2.4) * 0.12);
  };

  // Sala
  mueble(80, 132, 126, 290, 1, tele);
  mueble(84, 298, 118, 332, 0, planta);
  mueble(312, 135, 410, 325, 0, (g, w, d) => {
    caja(g, w, 0.02, d, 0x2b2b30, 0, 0, 0);
    cil(g, 0.46, 0.05, 0xf4f1ea, 0, 0.36, 0); cil(g, 0.07, 0.36, 0x555555, 0, 0, 0);
    for (const z of [-0.25, 0.25]) cil(g, 0.08, 0.09, 0x8c5a3c, 0, 0.41, z);
    bola(g, 0.09, 0xe86f8a, -0.05, 0.47, 0);
  });
  mueble(423, 130, 513, 328, 3, (g, w, d) => {   // sofa
    caja(g, w - 0.06, 0.4, d - 0.04, 0x4d7c8a, 0, 0, 0, 0.1);
    caja(g, w - 0.04, 0.85, 0.28, 0x446e7b, 0, 0, -d / 2 + 0.14, 0.12);
    for (const s of [-1, 1]) caja(g, 0.2, 0.62, d, 0x446e7b, s * (w / 2 - 0.1), 0, 0, 0.09);
    for (const s of [-1, 1]) caja(g, w * 0.36, 0.14, d * 0.62, 0x5b90a0, s * w * 0.19, 0.4, 0.1, 0.07);
  });
  // Comedor
  mueble(218, 576, 372, 682, 0, (g, w, d) => {
    caja(g, w, 0.07, d, 0x9c6b42, 0, 0.72, 0);
    for (const x of [-1, 1]) for (const z of [-1, 1]) caja(g, 0.07, 0.72, 0.07, 0x6d4a31, x * (w / 2 - 0.1), 0, z * (d / 2 - 0.1));
    cil(g, 0.15, 0.02, 0xffffff, 0, 0.79, 0.25); cil(g, 0.13, 0.14, 0x2f8f83, 0, 0.79, -0.1, 0.08);
  });
  const silla = (g) => {   // respaldo hacia -z
    caja(g, 0.42, 0.06, 0.42, 0xb98556, 0, 0.45, 0);
    for (const x of [-1, 1]) for (const z of [-1, 1]) caja(g, 0.05, 0.45, 0.05, 0x6d4a31, x * 0.17, 0, z * 0.17);
    caja(g, 0.42, 0.48, 0.05, 0xb98556, 0, 0.5, -0.19);
  };
  for (const [x, y, f] of [[265,552,0],[322,552,0],[260,708,2],[320,708,2],[195,630,1],[393,630,3]])
    mueble(x - 22, y - 22, x + 22, y + 22, f, silla);
  mueble(475, 545, 515, 585, 0, planta);
  // Cocina en L
  mueble(78, 846, 150, 1062, 0, (g, w, d) => {
    caja(g, w, 0.86, d, 0xe9e4da, 0, 0, 0); caja(g, w + 0.02, 0.052, d + 0.02, 0x4a4a4f, 0, 0.86, 0);
    caja(g, 0.45, 0.02, 0.42, 0xbfc5ca, 0, 0.91, -0.24);
    cil(g, 0.025, 0.28, 0xd5dbe0, -0.24, 0.91, -0.24); caja(g, 0.2, 0.03, 0.03, 0xd5dbe0, -0.15, 1.17, -0.24);
    for (let i = 0; i < 5; i++) caja(g, 0.4, 0.012, 0.025, 0x9aa0a6, 0, 0.91, -0.7 - i * 0.07);
  });
  mueble(150, 995, 295, 1062, 2, (g, w, d) => {
    caja(g, w, 0.86, d, 0xe9e4da, 0, 0, 0); caja(g, w, 0.05, d + 0.02, 0x4a4a4f, 0, 0.86, 0);
    caja(g, 0.66, 0.025, 0.55, 0x1c1c1f, 0.12, 0.91, 0);
    for (const x of [-0.16, 0.16]) for (const z of [-0.13, 0.13]) cil(g, 0.09, 0.03, 0x777777, 0.12 + x, 0.93, z);
    cil(g, 0.13, 0.16, 0xc0392b, -0.04, 0.96, -0.13);
  });
  // Cuarto 1 y 2
  mueble(522, 140, 556, 255, 1, tele);
  mueble(790, 130, 958, 272, 3, cama(0x3f6db5));
  mueble(893, 288, 958, 343, 3, mesita);
  mueble(803, 460, 958, 512, 2, comoda);
  mueble(704, 474, 800, 512, 2, zapatero);
  mueble(522, 537, 556, 652, 1, tele);
  mueble(786, 521, 958, 665, 3, cama(0xb5485d));
  mueble(895, 680, 958, 733, 3, mesita);
  mueble(803, 850, 958, 900, 2, comoda);
  mueble(524, 852, 640, 900, 2, zapatero);
  // Lavanderia
  for (const y of [152, 202]) mueble(970, y - 24, 1032, y + 24, 1, (g, w, d) => {
    caja(g, w, 0.9, d, 0xf2f4f5, 0, 0, 0);
    const a = mesh(new THREE.TorusGeometry(0.15, 0.03, 10, 24), M(0x8d979e), 0, 0.45, d / 2, g); a.castShadow = false;
    mesh(new THREE.CircleGeometry(0.14, 24), M(0x34566b), 0, 0.45, d / 2 + 0.005, g);
    caja(g, w - 0.1, 0.08, 0.02, 0x555b60, 0, 0.77, d / 2);
  });
  mueble(972, 373, 1075, 403, 0, (g, w) => {   // cilindro de gas acostado
    const c = mesh(new THREE.CapsuleGeometry(0.14, w - 0.34, 8, 20), M(0x3d9bd0), 0, 0.15, 0, g); c.rotation.z = Math.PI / 2;
    cil(g, 0.05, 0.07, 0x555555, -w / 2 + 0.2, 0.28, 0);
  });
  // Bano
  mueble(968, 413, 1180, 563, 0, (g, w, d) => {   // ducha
    caja(g, w, 0.04, d, 0x8fb4bf, 0, 0, 0);
    const v = mesh(new THREE.BoxGeometry(1.06, 1.9, 0.03), M(0xcdeaf2, { transparent: true, opacity: 0.35, roughness: 0.1 }), -w / 2 + 0.55, 0.95, d / 2, g); v.castShadow = false;
    cil(g, 0.02, 2.05, 0xc9d0d5, -0.3, 0, -d / 2 + 0.06); caja(g, 0.03, 0.03, 0.5, 0xc9d0d5, -0.3, 2.02, -d / 2 + 0.3);
    cil(g, 0.13, 0.04, 0xc9d0d5, -0.3, 1.99, -d / 2 + 0.55);
  });
  mueble(1103, 683, 1180, 732, 3, (g, w, d) => {   // inodoro, tanque hacia -z
    caja(g, w, 0.75, 0.2, 0xffffff, 0, 0, -d / 2 + 0.1, 0.05);
    cil(g, 0.2, 0.4, 0xffffff, 0, 0, 0.08, 0.14); cil(g, 0.21, 0.05, 0xe8eef0, 0, 0.4, 0.08);
  });
  mueble(968, 688, 1018, 800, 1, (g, w, d) => {
    caja(g, w, 0.8, d, 0x6d4a31, 0, 0, 0); caja(g, w + 0.02, 0.06, d + 0.02, 0xf4f4f2, 0, 0.8, 0);
    cil(g, 0.17, 0.08, 0xffffff, 0, 0.86, 0.04, 0.12); cil(g, 0.02, 0.2, 0xc9d0d5, 0, 0.86, -0.18);
    caja(g, 0.6, 0.7, 0.02, 0xa9cfe0, 0, 1.15, -d / 2);
  });
  // Cuarto 3
  mueble(80, 1074, 262, 1130, 0, comoda);
  mueble(80, 1165, 140, 1220, 1, mesita);
  mueble(80, 1226, 250, 1368, 1, cama(0x4e9a6b));
  mueble(80, 1372, 140, 1426, 1, mesita);
  mueble(438, 1312, 472, 1388, 3, zapatero);
  mueble(436, 1392, 472, 1502, 3, comoda);
  // Cuarto 4
  mueble(493, 1075, 576, 1100, 0, tele);
  mueble(755, 1074, 802, 1180, 3, comoda);
  mueble(763, 1237, 802, 1330, 3, zapatero);
  mueble(748, 1333, 802, 1502, 3, comoda);
  mueble(478, 1346, 591, 1502, 2, cama(0x8456a8));
  mueble(595, 1440, 648, 1502, 2, mesita);
  // Cuarto 5
  mueble(1060, 1075, 1180, 1115, 0, comoda);
  mueble(809, 1240, 848, 1333, 1, zapatero);
  mueble(809, 1335, 860, 1502, 1, comoda);
  mueble(1040, 1337, 1182, 1502, 2, cama(0xd9822b));
  mueble(985, 1440, 1038, 1502, 2, mesita);

  // ---------- techo plano (azotea) ----------
  caja(techo, 11.34, 0.14, 14.04, 0xbcb5a8, 0, ALTO, 0, 0.02);
  for (const [w, d, x, z] of [[11.34, 0.16, 0, -6.94], [11.34, 0.16, 0, 6.94], [0.16, 13.72, -5.59, 0], [0.16, 13.72, 5.59, 0]])
    caja(techo, w, 0.45, d, 0xc86f4a, x, ALTO + 0.14, z);
  cil(techo, 0.55, 0.9, 0x2f6fb0, 3.6, ALTO + 0.14, -4.6);

  // ---------- nombres ----------
  function etiqueta(texto, px, py) {
    const c = document.createElement('canvas'); c.width = 512; c.height = 128;
    const x = c.getContext('2d'); x.font = 'bold 60px sans-serif';
    const w = x.measureText(texto).width + 56;
    x.fillStyle = 'rgba(255,255,255,.93)'; x.beginPath(); x.roundRect(256 - w / 2, 16, w, 96, 40); x.fill();
    x.fillStyle = '#1d2433'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(texto, 256, 68);
    const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace;
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, depthTest: false }));
    s.position.set(X(px), 1.7, Z(py)); s.scale.set(2.5, 0.625, 1); s.renderOrder = 10; etiquetas.add(s);
  }
  [['Sala',250,385],['Cocina',300,810],['Cuarto 1',720,330],['Cuarto 2',720,720],['Lavadora',1070,270],['Baño',1075,655],
   ['Pasillo',740,988],['Cuarto 3',300,1290],['Cuarto 4',645,1260],['Cuarto 5',975,1260]].forEach(e => etiqueta(...e));

  // nombres para animar en Blender: tipo_indice_segundo
  items.forEach((it, i) => { it.obj.name = `${it.tipo}_${i}_${Math.round(it.t0 * 1000)}`; });
  paredes.name = 'paredes'; techo.name = 'techo';

  const suave = p => p < 0.5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2;
  const clamp = v => Math.min(1, Math.max(0, v));
  const rebote = p => p < 0.7 ? (p / 0.7) ** 2 : 1 - Math.sin((p - 0.7) / 0.3 * Math.PI) * 0.06;

  // Estado de la construccion en el segundo s (paredes bajas durante el interior)
  function construir(s) {
    const subida = suave(clamp((s - 14) / 2));            // paredes a altura completa
    const bajada = suave(clamp((s - 21.3) / 1.6));        // se abre de nuevo al final
    const corte = 0.46 + 0.54 * subida * (1 - bajada);
    paredes.scale.y = corte;
    for (const it of items) {
      const o = it.obj;
      if (it.tipo === 'piso') { const p = clamp((s - it.t0) / 0.5); o.visible = p > 0; o.position.y = -(1 - suave(p)) * 0.5; }
      else if (it.tipo === 'pared') { const p = clamp((s - it.t0) / 0.9); o.visible = p > 0; o.scale.y = Math.max(0.001, suave(p)); }
      else if (it.tipo === 'dintel') o.visible = s >= it.t0 && corte > 0.97;
      else { const p = clamp((s - it.t0) / 0.6); o.visible = p > 0; o.position.y = (1 - rebote(p)) * 5; }
    }
    const baja = clamp((s - 16) / 1.4), sube = suave(clamp((s - 20.4) / 1.4));
    techo.visible = s > 16 && sube < 1;
    techo.position.y = (1 - rebote(baja)) * 7 + sube * 12;
    etiquetas.visible = s > 23;
  }
  return { casa, paredes, techo, etiquetas, items, construir };
}

export function luces(escena) {
  escena.background = new THREE.Color(0x1b2440);
  const cielo = new THREE.HemisphereLight(0xeaf2ff, 0x8a7a66, 1.5); cielo.name = 'cielo'; escena.add(cielo);
  const sol = new THREE.DirectionalLight(0xfff0d8, 2.0);
  sol.position.set(8, 15, 6); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -13, right: 13, top: 13, bottom: -13, far: 45 });
  sol.shadow.bias = -0.0004; sol.shadow.normalBias = 0.02; escena.add(sol);
}
