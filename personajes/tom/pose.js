// Usa tom.js (modelo oficial, sin tocarlo) fuera del navegador: graba cada trazo para repetirlo en Cairo o SVG.
// Solo agrega poses de piernas y la marca de la historia en el billete; el diseno sale siempre de tom.js.
// Servidor: node pose.js  -> una linea JSON {fn,args,T} por pedido, una linea JSON de trazos por respuesta.
const fs = require('fs'), path = require('path');
class Path2D {
  constructor(d) { this.c = []; if (d) this.svg(d); }
  moveTo(x, y) { this.c.push(['M', x, y]); this.x = x; this.y = y; }
  lineTo(x, y) { this.c.push(['L', x, y]); this.x = x; this.y = y; }
  bezierCurveTo(a, b, c, d, x, y) { this.c.push(['C', a, b, c, d, x, y]); this.x = x; this.y = y; }
  quadraticCurveTo(a, b, x, y) { const X = this.x, Y = this.y; this.bezierCurveTo(X + (a - X) * 2 / 3, Y + (b - Y) * 2 / 3, x + (a - x) * 2 / 3, y + (b - y) * 2 / 3, x, y); }
  closePath() { this.c.push(['Z']); }
  ellipse(x, y, rx, ry, a) { this.c.push(['E', x, y, Math.abs(rx), Math.abs(ry), a || 0]); }
  svg(d) {
    const t = d.match(/[a-zA-Z]|-?\d*\.?\d+(?:e-?\d+)?/g); let i = 0, k = ''; const n = () => +t[i++];
    while (i < t.length) {
      if (/[a-zA-Z]/.test(t[i])) k = t[i++];
      const r = k === k.toLowerCase(), X = r ? this.x : 0, Y = r ? this.y : 0;
      switch (k.toUpperCase()) {
        case 'M': this.moveTo(X + n(), Y + n()); k = r ? 'l' : 'L'; break;
        case 'L': this.lineTo(X + n(), Y + n()); break;
        case 'H': this.lineTo(X + n(), this.y); break;
        case 'V': this.lineTo(this.x, Y + n()); break;
        case 'Q': this.quadraticCurveTo(X + n(), Y + n(), X + n(), Y + n()); break;
        case 'C': this.bezierCurveTo(X + n(), Y + n(), X + n(), Y + n(), X + n(), Y + n()); break;
        case 'Z': this.closePath(); break;
        default: throw new Error('Trazo no soportado: ' + k);
      }
    }
  }
}
let ops = [];
const g = {};
for (const f of ['save', 'restore', 'translate', 'rotate', 'scale', 'fillText', 'fillRect']) g[f] = (...a) => { ops.push([f, ...a]); };
for (const f of ['fill', 'stroke', 'clip']) g[f] = p => { ops.push([f, p.c]); };
for (const f of ['fillStyle', 'strokeStyle', 'lineWidth', 'lineCap', 'lineJoin', 'font', 'textAlign', 'textBaseline']) Object.defineProperty(g, f, { set(v) { ops.push([f, v]); } });
function cambia(s, a, b) { if (s.split(a).length !== 2) throw new Error('tom.js cambio; revisar pose.js: ' + a); return s.replace(a, () => b); }
let src = fs.readFileSync(path.join(__dirname, 'tom.js'), 'utf8');
src = cambia(src, "tube('M-42 -190 Q-55 -110 -64 -28',30);tube('M42 -190 Q56 -110 64 -28',30);", "for(const d of o.piernas||['M-42 -190 Q-55 -110 -64 -28','M42 -190 Q56 -110 64 -28'])tube(d,30);");
src = cambia(src, 'for(const[x,s]of[[-66,-1],[66,1]]){g.save();g.translate(x,-14);', 'for(const[x,s,y=-14]of o.pies||[[-66,-1],[66,1]]){g.save();g.translate(x,y);');
const shoe = src.match(/cel\(P\('M-30 -26 C0 -40.*?'#fff'\);(?=g\.restore)/)[0];
const fuente = `${src}
const _bill=bill;bill=function(x,y,a,s=1){_bill(x,y,a,s);g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);g.translate(72,-24);
  const v=[...Array(6)].map((_,k)=>(k?'L':'M')+(17*Math.sin(k*4*Math.PI/5)).toFixed(2)+' '+(-17*Math.cos(k*4*Math.PI/5)).toFixed(2)).join(' ');stroke(v,4.5,'#fa8c0d');g.restore()};
function pierna(l){tube('M-8 '+(-l)+' L0 -14',30);${shoe}}`;
const api = new Function('g', 'Path2D', `let T=0;${fuente}
return (fn,args,t)=>{T=t;({tom,head,hand,bill,pierna})[fn](...args)}`)(g, Path2D);
function trazos(fn, args, T = 1) { ops = []; api(fn, args, T); return ops; }
/** Mismo dibujo como fragmento SVG (origen en los pies). */
function svg(fn, args, T = 1) {
  const f = v => +v.toFixed(2), d = c => c.map(q => q[0] === 'E' ? (() => { const [, x, y, rx, ry, a] = q, X = rx * Math.cos(a), Y = rx * Math.sin(a), r = f(a * 180 / Math.PI); return `M${f(x - X)} ${f(y - Y)}A${f(rx)} ${f(ry)} ${r} 1 1 ${f(x + X)} ${f(y + Y)}A${f(rx)} ${f(ry)} ${r} 1 1 ${f(x - X)} ${f(y - Y)}Z`; })() : q[0] + q.slice(1).map(f).join(' ')).join('');
  let out = '', st = { fillStyle: '#000', strokeStyle: '#000', lineWidth: 1, lineCap: 'butt', lineJoin: 'miter', font: '10px sans-serif' }, abre = 0; const pila = [];
  for (const [k, ...a] of trazos(fn, args, T)) {
    if (k in st) st[k] = a[0];
    else if (k === 'save') { pila.push([st, abre]); st = { ...st }; abre = 0; }
    else if (k === 'restore') { out += '</g>'.repeat(abre); [st, abre] = pila.pop(); }
    else if (k === 'translate') { out += `<g transform="translate(${f(a[0])} ${f(a[1])})">`; abre++; }
    else if (k === 'rotate') { out += `<g transform="rotate(${f(a[0] * 180 / Math.PI)})">`; abre++; }
    else if (k === 'scale') { out += `<g transform="scale(${a[0]} ${a[1]})">`; abre++; }
    else if (k === 'clip') { const id = 'tomc' + (svg.n = (svg.n || 0) + 1); out += `<clipPath id="${id}"><path d="${d(a[0])}"/></clipPath><g clip-path="url(#${id})">`; abre++; }
    else if (k === 'fill') out += `<path d="${d(a[0])}" fill="${st.fillStyle}"/>`;
    else if (k === 'stroke') out += `<path d="${d(a[0])}" fill="none" stroke="${st.strokeStyle}" stroke-width="${st.lineWidth}" stroke-linecap="${st.lineCap}" stroke-linejoin="${st.lineJoin}"/>`;
    else if (k === 'fillRect') out += `<rect x="${f(a[0])}" y="${f(a[1])}" width="${f(a[2])}" height="${f(a[3])}" fill="${st.fillStyle}"/>`;
    else if (k === 'fillText') { const z = +st.font.match(/([\d.]+)px/)[1]; out += `<text x="${f(a[1])}" y="${f(a[2] + z * .346)}" font-family="DejaVu Sans" font-weight="900" font-size="${z}" text-anchor="middle" fill="${st.fillStyle}">${a[0]}</text>`; }
  }
  return out + '</g>'.repeat(abre);
}
module.exports = { trazos, svg, fuente };
if (require.main === module && process.argv[2] === 'fuente') process.stdout.write(fuente); // para usar en una pagina: requiere g y T globales
else if (require.main === module) require('readline').createInterface({ input: process.stdin }).on('line', l => { const q = JSON.parse(l); process.stdout.write(JSON.stringify(trazos(q.fn, q.args, q.T)) + '\n'); });
