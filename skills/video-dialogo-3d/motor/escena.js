// Motor de Elena y Jesus: camaras, luz, fondos, globos, tarjetas y objetos. Usa motor.js (golpes, transiciones, subtitulos, cartel) y duo.js.
for(const k in MOOD)delete MOOD[k];   // las calles dibujadas de Tom no se usan aqui
const ANT='Anton',IMG={},DESF={};
{const a=window.load;window.load=async p=>{await document.fonts.load(`40px ${ANT}`);await Promise.all(Object.entries(window.IMGS||{}).map(async([k,s])=>{const i=new Image();i.src=s;await i.decode();IMG[k]=i;DESF[k]=[0,5,12].map(b=>{const e=b?.5:1;return layer(()=>{g.filter=b?`blur(${b*e}px)`:'none';g.drawImage(i,0,0,i.width*e,i.height*e);g.filter='none'},Math.round(i.width*e),Math.round(i.height*e))})}));await DU.carga();await a(p)}}
// ---------- quien habla ----------
const quien=p=>P0.quien[p],turno=t=>{let p=-1;for(const q of P0.words){if(q[1]<=t+.05)p=q[3];else break}return p};
const COLVOZ={elena:['#ff4f9a','#fff'],jesus:['#ffd34a','#3a0a10'],otro:['#ffffff','#1a0d20']};
window.VOZCOLOR=q=>COLVOZ[quien(q[3])]||COLVOZ.otro;
const ABRE={A:1,E:.74,O:.86,U:.55,M:0};
// habla, respiracion, parpadeo y cabezas; o cambia lo que la toma pida
function vida(t,o={}){const[m,op]=P0.mouth[Math.min(P0.mouth.length-1,Math.max(0,Math.round(t*30)))]||['M',0],w=quien(turno(t)),b=op*(ABRE[m]??.8),par=(s,c)=>{const x=(t+s)%c;return x<.2?Math.sin(x/.2*Math.PI):0};let ult=-9;for(const q of P0.words){if(q[1]<=t)ult=q[1];else break}const nod=5*Math.max(0,1-(t-ult)/.22),E=w==='elena',J=w==='jesus';
  return{t,em:E?b:0,jm:J?b:0,eb:par(.7,3.7),jb:par(2.1,4.3),eh:[3*Math.sin(t*1.3)+(E?2.5*Math.sin(t*5.1):0),2*Math.sin(t*1.7)+(E?nod:0)],jh:[3*Math.sin(t*1.1+2),2*Math.sin(t*1.5+1)+(J?nod:0)],mano:J?-9*Math.abs(Math.sin(t*3.1))-nod:2*Math.sin(t*1.2),...o}}
// ---------- camaras: punto de la imagen (fx,fy) en el punto de pantalla (sx,sy) ----------
const PLANOS=HOR?{lejos:[.72,543,1448,960,1110],dos:[1.22,520,300,620,450],centro:[1.22,520,300,960,450],der:[1.22,520,300,1330,450],elena:[1.72,385,350,1240,480],jesus:[1.6,650,250,700,470],ojos:[2.35,385,345,1240,470]}
 :{lejos:[1.0,543,1448,540,1990],dos:[1.3,520,330,540,985],elena:[1.85,392,360,540,960],jesus:[1.7,655,250,540,900],ojos:[2.5,390,345,540,900],mano:[1.55,790,620,540,900]};
// zona sin caras de cada plano: [x,y,ancho,alto]. Ahi van tarjetas, objetos y titulos
const LIBRES=HOR?{dos:[1570,400,600,560],der:[370,400,600,560],elena:[290,400,500,560],ojos:[230,400,400,560],jesus:[1630,400,500,560],centro:[1650,300,420,400],lejos:[1600,300,560,420]}:{};
const libre=p=>LIBRES[p]||[540,300,900,400];
const LUZ3={cuarto:['255,170,95','40,70,190'],calle:['255,140,90','90,50,170'],plaza:['255,225,150','60,120,210'],cielo:['255,235,170','70,120,230']};
function fondo3(n,b=1,z=1,dx=0,dy=0){const v=(DESF[n]||[])[b];if(!v){g.fillStyle=lgr(0,0,0,H,'#2a4fb8','#8a5bd0','#ffb27a');g.fillRect(-60,-60,W+120,H+120);nubes(W*.3,H*.25,1,'#fff','#c9d6ff');nubes(W*.8,H*.4,.8,'#fff','#c9d6ff');return}const s=Math.max(W/v.width,H/v.height)*(HOR?1.14:1.32)*z,w=v.width*s,h=v.height*s,m=(h-H)/2-50;g.drawImage(v,CX-w/2+Math.max(-(w-W)/2+50,Math.min((w-W)/2-50,dx+(HOR?0:w*.07))),CY-h/2+Math.max(-m,Math.min(m,dy+(HOR?m*.1:-m))),w,h)}
function luces3(n,a=1){const[A,B]=LUZ3[n]||LUZ3.cielo;g.save();g.globalCompositeOperation='soft-light';g.globalAlpha=a;g.fillStyle=lgr(W,0,0,H,`rgba(${A},.6)`,`rgba(${A},.05)`,`rgba(${B},.6)`);g.fillRect(0,0,W,H);g.restore();g.save();g.globalCompositeOperation='screen';g.globalAlpha=a;for(let i=0;i<5;i++){const h=1.75+i*.2+.03*Math.sin(T*.7+i*2);g.beginPath();g.moveTo(W+60,-60);g.arc(W+60,-60,2400,h-.05,h+.05);g.fillStyle=rgr(W+60,-60,1900,`rgba(${A},.2)`,`rgba(${A},0)`);g.fill()}g.restore();motas(T,A,30)}
const BORDE=buf(DU.cv.width>>1,DU.cv.height>>1);
// los dos personajes. p: nombre de plano o [z,fx,fy,sx,sy]; q: acercamiento extra
function duo(p,e,q=1,o={}){const a=typeof p==='string'?PLANOS[p]:p,[z,fx,fy,sx,sy]=a,v=DU.pinta({z:z*q,fx,fy,sx:sx+(o.dx||0),sy:sy+(o.dy||0)},e),mx=W*(DU.M-1)/2,my=H*(DU.M-1)/2;r=BORDE.getContext('2d'),w=BORDE.width,h=BORDE.height;g.drawImage(v,-mx,-my);
  // luz de borde suave, desde arriba a la derecha
  r.globalCompositeOperation='copy';r.drawImage(v,0,0,w,h);r.globalCompositeOperation='destination-out';r.drawImage(v,-5,5,w,h);r.globalCompositeOperation='source-in';r.fillStyle=`rgb(${(LUZ3[o.luz]||LUZ3.cielo)[0]})`;r.fillRect(0,0,w,h);g.save();g.globalCompositeOperation='screen';g.globalAlpha=o.borde??.45;g.drawImage(BORDE,-mx,-my,v.width,v.height);g.restore()}
/* toma completa. o: {fondo, plano, acerca, gira, borroso, estado:{}, detras(), delante(), luz}
   detras/delante dibujan en coordenadas de pantalla, entre el fondo y los personajes o encima de ellos */
function toma(t,u,d,o={}){const k=cl(u/d),ac=o.acerca??.07,q=1+ac*sm(k),pl=o.plano||'dos',cer=!['lejos'].includes(pl),z=PUNCH;g.save();g.translate(CX,CY);g.rotate((o.gira||0)*(1-k*.6));g.scale(z,z);g.translate(-CX,-CY);
  fondo3(o.fondo,o.borroso??(['elena','jesus','ojos'].includes(pl)?2:1),(cer?1.12:1)+ac*.4*k,(o.pan??18)*Math.sin(t*.35)-(o.dx||0)*.3,o.fy||0);g.fillStyle=rgr(CX,CY,Math.max(W,H)*.7,'rgba(10,4,30,0)','rgba(10,4,30,.32)');g.fillRect(-60,-60,W+120,H+120);if(o.detras)o.detras();duo(pl,vida(t,typeof o.estado==='function'?o.estado(t,u):o.estado),q,{luz:o.luz||o.fondo,dx:o.dx,dy:o.dy,borde:o.borde});g.restore();luces3(o.luz||o.fondo,o.calma?.8:1);if(o.delante)o.delante()}
// punto de la imagen oficial en la pantalla (para colgar lagrimas, gotas, corazones...)
const en3=(p,x,y,q=1,o={})=>{const[z,fx,fy,sx,sy]=typeof p==='string'?PLANOS[p]:p;return[sx+(o.dx||0)+(x-fx)*z*q,sy+(o.dy||0)+(y-fy)*z*q]};
// ---------- textos y piezas ----------
const AMA=['#fff59a','#ffc400'],BLA3=['#ffffff','#e6e9ff'];
const grito=(s,x,y,z,col,v,r=-.04,o={})=>letras(s,x,y,z,col||AMA,v,r,{f:ANT,max:W*.88,ola:4,...o});
function obj(n,x,y,an,r=0,o={}){const i=IMG[n];if(!i||an<=0)return;const h=an*i.height/i.width;if(o.brillo)glow(x,y,an*1.1,o.brillo,.8);g.save();g.translate(x,y);g.rotate(r);g.scale(o.sx??1,1);g.shadowColor='rgba(10,4,25,.55)';g.shadowBlur=34;g.shadowOffsetX=14;g.shadowOffsetY=26;g.globalAlpha=o.a??1;g.drawImage(o.b?DESF[n][o.b]:i,-an/2,-h/2,an,h);g.restore()}
// objetos que caen, en tres planos de profundidad. zona 'lados' deja libre el centro (las caras)
function llueve(n,u,q=14,o={}){if(u<0)return;const an=o.tam||150;for(let i=0;i<q;i++){const p=i%3,s=[.55,.9,1.5][p],v=(700+500*rnd(i))*s,y=(rnd(i+3)*(H+700)*.55+v*u)%(H+700)-340-260*(u<.35?1-u/.35:0),l=o.zona==='todo'?rnd(i+9)*W:(i%2?W*(.8+.22*rnd(i+9)):W*(-.02+.22*rnd(i+9)));obj(n,l+30*Math.sin(u*3+i),y,an*s,u*(3+4*rnd(i+5))*(i%2?1:-1),{b:p===2?1:0,sx:Math.cos(u*(4+3*rnd(i+2))+i)})}}
// globo de dialogo o pensamiento con texto corto. c: punto de la boca al que apunta
function globo(s,x,y,k,o={}){if(k<=0)return;const L=s.split('\n'),z=o.tam||74,J=o.quien==='jesus';g.font=`${z}px "${LIT}"`;const w=Math.max(...L.map(l=>g.measureText(l).width))+90,h=L.length*z*1.12+58,p=pop(k);en(x,y,p,()=>{const b=box(-w/2,-h/2,w,h,54),q=new Path2D();if(o.c&&!o.piensa){const a=Math.atan2(o.c[1]-y,o.c[0]-x),cx=Math.cos(a)*w*.3,cy=Math.sign(Math.sin(a)||1)*(h/2-6);q.moveTo(cx-34,cy);q.lineTo(cx+(o.c[0]-x-cx)*.35,cy+(o.c[1]-y-cy)*.45);q.lineTo(cx+34,cy);q.closePath()}
  g.save();g.shadowColor='rgba(10,4,25,.5)';g.shadowBlur=30;g.shadowOffsetY=18;g.fillStyle='#fff';g.fill(b);g.restore();const col=J?['#8f1420','#5e0a14']:['#ffffff','#ffe3ef'];g.lineWidth=16;g.strokeStyle='#1a0d20';g.lineJoin='round';g.stroke(b);g.stroke(q);g.fillStyle=lgr(0,-h/2,0,h/2,...col);g.fill(b);g.fill(q);if(o.piensa&&o.c)for(let i=1;i<4;i++){const f=.3+i*.17,X=(o.c[0]-x)*f,Y=(o.c[1]-y)*f+30,e=circ(X,Y,26-6*i);g.stroke(e);g.fill(e)}
  g.fillStyle='rgba(255,255,255,.35)';g.fill(box(-w/2+22,-h/2+10,w-44,16,8));L.forEach((l,i)=>di(l,0,(i-(L.length-1)/2)*z*1.12+4,z,J?'#fff3d0':'#2a1030'))},(o.r??-.03)+.012*Math.sin(T*2.2))}
// tarjeta con cabecera (comparar, cifra, nota escrita)
function tarjeta3(x,y,w,h,k,o={}){if(k<=0)return;en(x,y,pop(k),()=>{g.save();g.shadowColor='rgba(10,4,25,.6)';g.shadowBlur=50;g.shadowOffsetY=28;g.fillStyle='#000';g.fill(box(-w/2,-h/2,w,h,36));g.restore();const c=o.col||['#fffaf0','#f2dcb8'];g.fillStyle=lgr(0,-h/2,0,h/2,...c);g.fill(box(-w/2,-h/2,w,h,36));if(o.cab){g.save();g.clip(box(-w/2,-h/2,w,h,36));g.fillStyle=o.ccab||'#c21f36';g.fillRect(-w/2,-h/2,w,110);g.restore();di(o.cab,0,-h/2+58,66,'#fff',ANT)}g.lineWidth=10;g.strokeStyle=o.borde||'#1a0d20';g.stroke(box(-w/2,-h/2,w,h,36));if(o.dentro)o.dentro(w,h)},o.r??-.03)}
// texto manuscrito que se va escribiendo: n de 0 a 1
const escribe=(s,x,y,z,n,col='#3a1a10')=>{const L=s.split('\n'),tot=s.length;let q=Math.floor(tot*cl(n));L.forEach((l,i)=>{if(q>0)di(l.slice(0,q),x,y+(i-(L.length-1)/2)*z*1.15,z,col,MAR);q-=l.length})};
function corazones(x,y,u,n=12,s=1){if(u<0)return;for(let i=0;i<n;i++){const q=((u*.5+rnd(i))%1),X=x+(rnd(i+4)-.5)*520*s+40*Math.sin(u*2+i),Y=y-q*620*s;g.save();g.globalAlpha=Math.sin(q*Math.PI);en(X,Y,(.35+.6*rnd(i+8))*s*Math.min(1,u*3),()=>cel(P('M0 46C-86 -10 -56 -70 0 -30C56 -70 86 -10 0 46Z'),'#ff6aa5','#c2185b',{dx:10,dy:-10,lw:8}),.3*Math.sin(u*3+i));g.restore()}}
const enfado=(x,y,s,k)=>en(x,y,s*pop(k)*(1+.08*Math.sin(T*22)),()=>{for(let i=0;i<4;i++){g.save();g.rotate(i*Math.PI/2);stroke('M14 -58Q16 -16 58 -14',24,'#4a0008');stroke('M14 -58Q16 -16 58 -14',14,'#ff2b3a');g.restore()}},.1);
const sudor=(x,y,s,k)=>k>0&&en(x,y+26*cl(k),s*pop(k),()=>{const p=P('M0 -56C34 -14 44 6 44 24A44 44 0 0 1 -44 24C-44 6 -34 -14 0 -56Z');cel(p,'#d8f4ff','#5ab4f0',{dx:12,dy:-12,lw:8})},.2);
const lagrima=(p,u,q=1)=>{for(const[x,y,o]of[[318,402,0],[446,372,.6]]){const k=((u+o)*.55)%1,[X,Y]=en3(p,x-6*k,y+95*k,q);g.save();g.globalAlpha=Math.min(1,(1-k)*3);en(X,Y,.34*(.5+.5*Math.min(1,k*4)),()=>cel(P('M0 -56C34 -14 44 6 44 24A44 44 0 0 1 -44 24C-44 6 -34 -14 0 -56Z'),'#e4f7ff','#7cc4f4',{dx:12,dy:-12,lw:4}));g.restore()}};
TONO.plata=['#ffb31a','#1a0d20'];
// colores e iconos de los subtitulos propios de esta serie; cada historia puede sumar los suyos
for(const k in CLAVE)delete CLAVE[k];
const clave=o=>{for(const[k,l]of Object.entries(o))for(const w of l.split(' '))CLAVE[w]=k};
Object.assign(ICO,{amor:ICO.amor,objeto:null});for(const k of['agua','plata','roto','rojo','astro','hora','bus'])if(k!=='hora')ICO[k]=null;
clave({amor:'amor gracias perdón esperanza confiar',fuerte:'nunca nadie todo miedo jesús dios',hora:'hoy mañana'});
