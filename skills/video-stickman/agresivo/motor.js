// Motor agresivo (vertical u horizontal): camara, transiciones, golpes y subtitulos interactivos. Las tomas viven en SC (historias/NOMBRE/tomas.js). Una historia puede ampliar GX, CLAVE, TONO, ICO y definir window.HUD.
let P0,PUNCH=1;const SC={};
const lim=s=>s.toLowerCase().replace(/[^a-záéíóúñü0-9]/g,'');
const en_=(p,w,n=1)=>{for(const q of P0.words)if(q[3]===p&&lim(q[0])===w&&--n===0)return q;throw new Error('Palabra no encontrada: '+p+' '+w)};
const WT=(p,w,n)=>en_(p,w,n)[1],WF=(p,w,n)=>en_(p,w,n)[2];
function cam(x,y,z,r,fn){g.save();g.translate(CX,CY);g.rotate(r);const s=z*PUNCH*(1+Math.abs(r)*.5);g.scale(s,s);g.translate(-x,-y);fn();g.restore()}
const GX={rest:[118,-205,'fist'],open:[190,-300,'open'],point:[225,-390,'point'],up:[150,-560,'point'],chest:[30,-290,'open'],fist:[200,-430,'fist'],show:[205,-330,'open'],think:[62,-378,'fist'],both:[205,-450,'open'],give:[250,-330,'fist']};
// gestos enganchados a palabras: [[segundo,'gesto'],...]
function gesto(seq,t){let k=0;while(k+1<seq.length&&t>=seq[k+1][0]-.1)k++;const a=GX[seq[Math.max(0,k-1)][1]],b=GX[seq[k][1]],x=k?cl((t-seq[k][0]+.1)/.32):1,e=x>=1?1:1+2.7*(x-1)**3+1.7*(x-1)**2;let w=-9;for(const q of P0.words){if(q[1]<=t)w=q[1];else break}const bt=Math.max(0,1-(t-w)/.2);
  return{R:[lp(a[0],b[0],e),lp(a[1],b[1],e)-14*bt,x>.35?b[2]:a[2]],L:seq[k][1]==='both'?[-205,-450,'open']:[-118,-205,'fist'],bill:false,brow:9*bt,nod:8*bt,tilt:.03*Math.sin(t*2.3)+(seq[k][1]==='think'?.07:0)}}
const boca=t=>{const[m,op]=P0.mouth[Math.min(P0.mouth.length-1,Math.round(t*30))]||['M',0];return{m,op}};
function heroe(x,y,s,o={},col,a){shadow(x,y+4,230*s);actores(()=>en(x,y,s,()=>tom(Object.assign({bill:false,L:[-118,-205,'fist']},o)),o.giro||0),col,a)}
function donJulio(x,y,s,o={},col,a){shadow(x,y+4,230*s);actores(()=>en(x,y,s,()=>julio(o)),col,a)}
const paso=(t,v=2.6,A=105,h=62)=>{const f=q=>[Math.cos(q)*A,-Math.max(0,-Math.sin(q))*h],a=t*v*6.283,p=[f(a),f(a+Math.PI)];return{pies:p.map(([x,y])=>[x,1,y-14]),piernas:p.map(([x,y],i)=>`M${i?30:-30} -190 Q${(x+(i?30:-30))/2+28} ${-112+y*.6} ${x-2} ${y-28}`)}};
const SENT={piernas:['M-30 -190 Q95 -228 100 -114','M30 -190 Q135 -232 152 -110'],pies:[[102,1,-100],[154,1,-98]]};
function luces(k){const C={oro:['255,190,80','30,20,110'],tarde:['255,110,90','40,10,90'],lluvia:['90,130,230','8,12,50']}[k];g.save();g.globalCompositeOperation='soft-light';g.fillStyle=lgr(0,0,W,H,`rgba(${C[0]},.75)`,`rgba(${C[0]},.1)`,`rgba(${C[1]},.8)`);g.fillRect(0,0,W,H);g.restore();
  if(k!=='lluvia'){g.save();g.globalCompositeOperation='screen';for(let i=0;i<5;i++){const a=.72+i*.19+.03*Math.sin(T*.8+i*2);g.beginPath();g.moveTo(-60,-60);g.arc(-60,-60,2300,a-.045,a+.045);g.fillStyle=g.createRadialGradient(-60,-60,60,-60,-60,1900);g.fillStyle.addColorStop(0,`rgba(${C[0]},.30)`);g.fillStyle.addColorStop(1,`rgba(${C[0]},0)`);g.fill()}g.restore()}motas(T,C[0])}
function vineta(a=.5){const V=g.createRadialGradient(CX,CY-60,560,CX,CY,1240);V.addColorStop(0,'rgba(16,4,34,0)');V.addColorStop(1,`rgba(16,4,34,${a})`);g.fillStyle=V;g.fillRect(0,0,W,H)}
function gris(a){g.save();g.globalCompositeOperation='saturation';g.globalAlpha=a;g.fillStyle='#777';g.fillRect(-3000,-3000,8000,8000);g.restore()}
// ---------- subtitulos interactivos ----------
const CLAVE={charco:'agua',agua:'agua',llover:'agua',chof:'agua',billete:'plata',veinte:'plata',dólares:'plata',dinero:'plata',pasaje:'plata',zapato:'roto',agujero:'roto',zapatillas:'rojo',oferta:'rojo',rojas:'rojo',estrella:'astro',misma:'astro',seis:'hora',ocho:'hora',hoy:'hora',hija:'amor',cumple:'amor',sonríes:'amor',julio:'amor',ayuda:'amor',autobús:'bus',anciano:'fuerte',descalzo:'fuerte',puerta:'fuerte',perdí:'fuerte',suyo:'astro',mano:'fuerte',persiana:'fuerte',cierra:'fuerte',juzgando:'fuerte',sola:'fuerte',tom:'fuerte',todo:'fuerte',último:'bus'};
const TONO={agua:['#22a7ff','#fff'],plata:['#2fbf3a','#fff'],roto:['#7b5cff','#fff'],rojo:['#f0202f','#fff'],astro:['#ff9a1a','#fff'],hora:['#ff5a1f','#fff'],amor:['#ff3d8b','#fff'],bus:['#ffc21a','#1a0d20'],fuerte:['#ffd814','#1a0d20']};
const ICO={agua:()=>{const p=P('M0 -56C34 -14 44 6 44 24A44 44 0 0 1 -44 24C-44 6 -34 -14 0 -56Z');cel(p,'#9be2ff','#2389e8',{dx:12,dy:-12,lw:9})},plata:()=>{_bill(0,0,0,.72)},roto:()=>en(-14,10,1.05,()=>pierna(60)),rojo:()=>zapa(0,0,.42,-.15),astro:()=>estrella(0,0,58,1,14),hora:()=>reloj(0,0,56,6,0),amor:()=>cel(P('M0 46C-86 -10 -56 -70 0 -30C56 -70 86 -10 0 46Z'),'#ff6aa5','#c2185b',{dx:10,dy:-10,lw:9}),bus:()=>bus(0,38,.17),fuerte:null};
let GRUPOS=null;
function agrupa(){GRUPOS=[];let a=[];P0.words.forEach((q,i)=>{a.push(q);const n=P0.words[i+1],l=a.reduce((s,x)=>s+x[0].length+1,0);if(!n||n[3]!==q[3]||/[.,:;?!»]$/.test(q[0])||a.length>=3||l+n[0].length>17){GRUPOS.push(a);a=[]}})}
function subtitulos(t,y=HOR?955:1465){if(!GRUPOS)agrupa();const k=GRUPOS.findIndex((a,i)=>t>=a[0][1]-.06&&t<Math.min(a[a.length-1][2]+.35,GRUPOS[i+1]?GRUPOS[i+1][0][1]-.06:1e9));if(k<0)return;const a=GRUPOS[k];let act=0;a.forEach((q,i)=>{if(t>=q[1]-.04)act=i});
  g.save();let z=HOR?92:104;g.font=`${z}px "${LIT}"`;const esp=30,med=()=>a.map(q=>g.measureText(q[0]).width);let w=med(),tot=w.reduce((s,x)=>s+x,0)+esp*(a.length-1);if(tot>930){z*=930/tot;g.font=`${z}px "${LIT}"`;w=med();tot=w.reduce((s,x)=>s+x,0)+esp*(a.length-1)}
  const entra=pop((t-a[0][1]+.06)/.75);g.translate(CX,y);g.rotate((k%2?1:-1)*.022);g.scale(entra,entra);g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
  // la palabra activa se hace sitio: las vecinas se apartan para que nunca se pisen
  const ex=a.map((q,i)=>{const p=pop((t-q[1]+.04)/.6),s=a[i+1]?cl((t-a[i+1][1]+.04)/.12):0;return i===act?(w[i]*.14+64)*Math.max(0,p):i===act-1?(w[i]*.14+64)*(1-s):0});let x=-(tot+ex.reduce((s,v)=>s+v,0))/2;const lib=Math.min(1,1000/(tot+Math.max(...w)*.14+64));g.scale(lib,lib);
  const it=a.map((q,i)=>{const r={q,i,x:x+(w[i]+ex[i])/2,w:w[i]};x+=w[i]+ex[i]+esp;return r});it.sort((p,q)=>(p.i===act)-(q.i===act));
  for(const{q,i,x,w}of it){const c=CLAVE[lim(q[0])],v=t-q[1]+.04,on=i===act,ya=v>=0,b=on?pop(v/.6):1,s=on?1.06+.16*Math.max(0,1-v/.2)+(c?.08:0):c&&ya?1.03:.94;g.save();g.translate(x,on?-10*b:0);
    if(on){const[f,cc]=TONO[c]||(P0.quien?[{N:'#ffd27a',T:'#7fe3ff'}[P0.quien[q[3]]],'#1a0d20']:['#ffffff','#1a0d20']);g.rotate((i%2?1:-1)*.035*b);if(c&&c!=='agua')g.translate(Math.sin(t*60)*5*Math.max(0,1-v/.3),0);g.scale(s,s);const h=z*1.12,ww=(w+44)*Math.min(1,.55+.45*b);g.fillStyle='rgba(16,4,34,.85)';g.fill(box(-ww/2+7,-h/2+11,ww,h,26));g.fillStyle=f;g.fill(box(-ww/2,-h/2,ww,h,26));g.lineWidth=7;g.strokeStyle='#150a20';g.stroke(box(-ww/2,-h/2,ww,h,26));g.fillStyle='rgba(255,255,255,.28)';g.fill(box(-ww/2+9,-h/2+8,ww-18,h*.26,14));g.fillStyle=cc;g.fillText(q[0],0,4);
      if(c&&ICO[c])en(ww/2-10,-h*.72-18*Math.abs(Math.sin(v*7))*Math.max(0,1-v),pop(v)*.95,ICO[c],.14*Math.sin(t*9));
      if(c&&v<.45){const e=out(v/.45);for(let n=0;n<10;n++){const an=n*.628;g.globalAlpha=1-e;g.fillStyle=n%2?f:'#fff';g.fill(circ(Math.cos(an)*(ww/2+110*e),Math.sin(an)*(h/2+90*e),11*(1-e)+2))}g.globalAlpha=1}}
    else{g.scale(s,s);g.lineWidth=z*.24;g.strokeStyle='#150a20';g.strokeText(q[0],3,7);g.strokeText(q[0],0,0);g.fillStyle=ya?(c?TONO[c][0]:'#fff'):'rgba(255,255,255,.62)';g.fillText(q[0],0,0)}g.restore()}
  g.restore()}
// ---------- transiciones ----------
const COLS=['#e11d2e','#ffd814','#fff','#7c3aed','#150a20'];const AUX=buf();
function copia(){const q=AUX.getContext('2d');q.globalCompositeOperation='copy';q.drawImage(c,0,0);return AUX}
const TR={
 glitch(u,t){if(u>.24)return;const k=1-u/.24,v=copia();for(let n=0;n<16;n++){const y=rnd(n+Math.floor(t*30))*(H-60),h=16+90*rnd(n+5);g.drawImage(v,0,y,W,h,(rnd(n+9+Math.floor(t*30))-.5)*260*k,y,W,h)}g.save();g.globalCompositeOperation='screen';g.globalAlpha=.3*k;g.drawImage(v,30*k,0);g.drawImage(v,-30*k,0);g.restore()},
 barras(u){if(u>.34)return;for(let k=0;k<5;k++){g.save();g.translate(lp(-520,W+640,out(u/.34))+k*96-190,CY);g.rotate(.35);g.globalAlpha=cl(1.6-u/.2);g.fillStyle=COLS[k];g.fillRect(-46,-1300,92,2600);g.restore()}},
 latigo(u,t,d=1){if(u>.26)return;const k=1-out(u/.26),v=copia();g.fillStyle='#150a20';g.fillRect(0,0,W,H);for(let n=6;n>=0;n--){g.globalAlpha=n?.22:1;const x=d*(k*W+n*70*k);g.drawImage(v,x,0);g.drawImage(v,x-d*W,0)}g.globalAlpha=1},
 latigoV(u){if(u>.26)return;const k=1-out(u/.26),v=copia();for(let n=6;n>=0;n--){g.globalAlpha=n?.22:1;const y=k*H+n*110*k;g.drawImage(v,0,y);g.drawImage(v,0,y-H)}g.globalAlpha=1},
 zoom(u){if(u>.26)return;const k=1-out(u/.26),v=copia();for(let n=0;n<7;n++){const s=1+k*(.25+n*.22);g.globalAlpha=n?.3*k:1;g.drawImage(v,CX-CX*s,CY-CY*s,W*s,H*s)}g.globalAlpha=1},
 iris(u){if(u>.4)return;const r=1300*out(u/.4);g.save();g.beginPath();g.rect(0,0,W,H);g.moveTo(CX+r,CY-60);g.arc(CX,CY-60,r,0,-2*Math.PI,true);g.fillStyle='#150a20';g.fill();g.lineWidth=60*(1-u/.4)+4;g.strokeStyle='#ffd814';g.beginPath();g.arc(CX,CY-60,r,0,7);g.stroke();g.restore()},
 giro(u){if(u>.3)return;const k=1-out(u/.3),v=copia();g.fillStyle='#150a20';g.fillRect(0,0,W,H);for(let n=4;n>=0;n--){g.save();g.globalAlpha=n?.28:1;g.translate(CX,CY);g.rotate(-(k*1.1+n*.07*k));const s=1+k*.9;g.scale(s,s);g.drawImage(v,-CX,-CY);g.restore()}g.globalAlpha=1},
 corte(){}};
window.load=async p=>{P0=p;await Promise.all([document.fonts.load(`40px "${LIT}"`),document.fonts.load(`40px "${MAR}"`)]);for(const k in MOOD)hazCapas(k)};
window.draw=t=>{const{tomas,END,golpes}=P0;T=t+1;let i=0;for(let k=1;k<tomas.length;k++)if(t>=tomas[k].t)i=k;const s=tomas[i],u=t-s.t,d=(tomas[i+1]?tomas[i+1].t:END)-s.t;
  let h=9,hn=0;golpes.forEach((q,n)=>{if(t>=q&&t-q<h){h=t-q;hn=n}});const boom=cl(1-h/.3),hit=i?cl(1-u/.26):0,beat=Math.pow(1-(t*P0.bpm/60)%1,6)*(s.calma&&P0.quien?.15:1);
  PUNCH=1+.13*hit*hit+.09*boom*boom+.012*beat;const sk=(s.calma?.25:1)*(22*hit*hit+24*boom*boom);
  g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';g.fillStyle='#150a20';g.fillRect(0,0,W,H);g.save();g.translate(CX+sk*Math.sin(t*97),CY+sk*Math.cos(t*83));g.rotate(.016*boom*(hn%2?1:-1));const z=1.03;g.scale(z,z);g.translate(-CX,-CY);SC[s.id](t,u,d,cl(u/d));g.restore();vineta(s.id==='abre'?.75:.45);
  if(h<.42&&!s.calma){const col=['255,255,255','255,216,20','255,70,80','60,220,255'][hn%4];if(h<.15){const k=1-h/.15,v=copia();g.save();g.globalCompositeOperation='screen';g.globalAlpha=.28*k;g.drawImage(v,30*k,0);g.drawImage(v,-30*k,0);g.restore();for(let n=0;n<7;n++){const y=rnd(n+hn*7+Math.floor(t*30))*(H-60);g.drawImage(v,0,y,W,20+50*rnd(n+3),(rnd(n+hn+Math.floor(t*30))-.5)*170*k,y,W,20+50*rnd(n+3))}}speed(t,col,CX,HOR?CY:860,1-h/.42);trozos(CX,HOR?CY:820,h,16)}
  if(i)(TR[s.tr]||TR.corte)(u,t,i%2?1:-1);if(i&&u<.1&&s.tr!=='corte'&&s.tr!=='iris'){g.fillStyle=`rgba(255,255,255,${.5*(1-u/.1)})`;g.fillRect(0,0,W,H)}
  g.save();g.globalAlpha=.35+.5*beat;g.strokeStyle='#ffd814';g.lineWidth=12;for(const[x,y,a,b]of[[30,30,1,1],[W-30,30,-1,1],[30,H-30,1,-1],[W-30,H-30,-1,-1]]){g.beginPath();const L=90+40*beat;g.moveTo(x+a*L,y);g.lineTo(x,y);g.lineTo(x,y+b*L);g.stroke()}g.restore();
  if(window.HUD)HUD(t,s.id);if(P0.sub)cartelSub(t-P0.sub.t,P0.sub);subtitulos(t);if(t>END-.3){g.fillStyle=`rgba(0,0,0,${cl((t-END+.3)/.3)})`;g.fillRect(0,0,W,H)}};
// Cartel mudo de suscripcion: entra, un dedo lo pulsa, cambia a "hecho" y se va (3 s). P0.sub={t,x,y,txt,hecho}
const cartelSub=(u,o)=>{if(u<0||u>3)return;const p=pop(u)*(1-sm((u-2.7)/.3)),h=u>1.15,q=cl((u-.55)/.55),b=u>1.02&&u<1.2?.93:1,A=h?['#8a90a8','#4c5268']:['#ff3b3b','#a80f1c'];if(p<=0)return;
  en(o.x??(HOR?245:W/2),o.y??(HOR?955:1215),p*b*(HOR?.8:1),()=>{cel(box(-250,-66,500,132,66),A[0],A[1],{dx:16,dy:-14,lw:12,lite:'rgba(255,255,255,.6)'});di(h?o.hecho||'SUSCRITO':o.txt||'SUSCRÍBETE',0,4,o.tam||78,'#fff');
    if(h)for(let i=0;i<10;i++){const a=i*.628,k=cl((u-1.15)/.5);g.globalAlpha=1-k;g.fillStyle=i%2?'#ffd814':'#fff';g.fill(circ(Math.cos(a)*(250+90*k),Math.sin(a)*(66+90*k),12*(1-k)))}g.globalAlpha=1;
    if(q>0&&u<2)en(lp(400,236,out(q)),lp(190,84,out(q)),1.5*(1-sm((u-1.6)/.3)),()=>hand(0,0,'point',-1.9))},-.03)};
