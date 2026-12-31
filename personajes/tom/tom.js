// TOM - modelo oficial. No modificar. Dibujar con tom(opciones); origen en los pies. Requiere g (contexto 2D) y T (tiempo en s).
const INK='#2a1408';
const P=d=>new Path2D(d);
const poly=pts=>{const p=new Path2D();pts.forEach((q,i)=>i?p.lineTo(...q):p.moveTo(...q));p.closePath();return p};
const circ=(x,y,rx,ry=rx,a=0)=>{const p=new Path2D();p.ellipse(x,y,rx,ry,a,0,7);return p};
function cel(p,base,shade,o={}){const{dx=18,dy=-14,lw=6,lite}=o;g.save();g.clip(p);g.fillStyle=shade;g.fill(p);g.translate(dx,dy);g.fillStyle=base;g.fill(p);g.restore();
  if(lite){g.save();g.clip(p);g.translate(-dx*.55,-dy*.55);g.lineWidth=Math.abs(dx)*.7;g.strokeStyle=lite;g.stroke(p);g.restore()}
  if(lw){g.lineWidth=lw;g.strokeStyle=INK;g.lineJoin='round';g.stroke(p)}}
function stroke(d,w,col){g.lineWidth=w;g.strokeStyle=col;g.lineCap='round';g.lineJoin='round';g.stroke(typeof d==='string'?P(d):d)}
const WH='#fffdf8',WS='#c9c2d8';
function tube(d,w){stroke(d,w+14,INK);stroke(d,w,WH);g.save();g.translate(5,6);stroke(d,w*.3,'rgba(120,105,160,.35)');g.restore()}
function hand(x,y,sh,a){g.save();g.translate(x,y);
  if(sh!=='fist'){g.rotate(a);const F={open:[[-.6,44],[-.2,52],[.2,50],[.58,40]],point:[[0,66]],grip:[]}[sh]||[];
    for(const[an,l]of F){const d=`M0 0L${Math.cos(an)*(l+8)} ${Math.sin(an)*(l+8)}`;stroke(d,30,INK);stroke(d,18,WH)}
    if(F.length){stroke('M0 0L12 -40',30,INK);stroke('M0 0L12 -40',18,WH)}}
  cel(circ(0,0,32,30),WH,WS,{dx:8,dy:-8,lw:7});if(sh==='fist'||sh==='grip')stroke('M-18 -8q18 -10 36 2M-16 10q18 -6 34 2',4,'#8d85a8');g.restore()}
function bill(x,y,a,s=1){g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);cel(P('M-105 -52 Q0 -62 105 -52 L102 52 Q0 44 -102 52Z'),'#a8d88a','#6da255',{dx:14,dy:-10,lw:7});
  stroke('M-88 -38 Q0 -46 88 -38 L86 36 Q0 30 -86 36Z',3,'#3d6b34');cel(circ(0,-4,30,34),'#e3f2d5','#b9d6a4',{dx:6,dy:-5,lw:3});g.fillStyle='#2a5222';g.textAlign='center';g.textBaseline='middle';g.font='900 40px "DejaVu Sans"';g.fillText('$',0,-3);g.font='900 26px "DejaVu Sans"';g.fillText('20',-66,-22);g.fillText('20',66,20);g.restore()}
const HAIR='M-138 -40 L-196 -92 L-140 -98 L-178 -176 L-102 -152 L-104 -224 L-40 -176 L-6 -244 L34 -180 L96 -228 L94 -164 L170 -176 L132 -124 L188 -82 L142 -74 L164 -10 L118 -40 L112 8 L78 -66 L42 -40 L30 -88 L-20 -52 L-44 -94 L-88 -48 L-96 -86 L-124 -30 Z';
function head(o){const{m='M',op=0,mood='smile',lx=0}=o;
  cel(circ(0,0,150,146),WH,WS,{dx:30,dy:-24,lw:9,lite:'rgba(255,255,255,.9)'});
  cel(P(HAIR),WH,'#bdb6d2',{dx:18,dy:-16,lw:9});
  for(const[ex,rx]of[[-42,38],[52,36]]){if((T%3.1)<.12){stroke(`M${ex-30} 4q30 18 60 0`,10,INK);continue}
    cel(circ(ex,0,rx,48),'#fff','#dcd7ea',{dx:8,dy:-8,lw:7});g.fillStyle='#140a04';g.fill(circ(ex+lx*13,6,20,27));g.fillStyle='#fff';g.fill(circ(ex+lx*13-7,-6,7,10));g.fill(circ(ex+lx*13+8,17,3.5))}
  const br={smile:'M-84 -66Q-46 -92 -10 -70M20 -70Q56 -92 94 -66',wow:'M-84 -84Q-46 -112 -10 -88M20 -88Q56 -112 94 -84',sad:'M-84 -58L-14 -84M24 -84L94 -58',doubt:'M-84 -62L-12 -52M20 -82Q56 -100 94 -74'}[mood];
  g.save();g.translate(0,-(o.brow||0));stroke(br,16,'#130a06');g.restore();
  g.save();g.translate(6,82);
  if(op<.1){stroke({smile:'M-36 -2Q0 30 38 -6',wow:'M-36 -2Q0 30 38 -6',sad:'M-30 16Q0 -10 32 16',doubt:'M-26 8Q4 2 30 -4'}[mood],10,INK)}
  else{const Wd={A:36,E:42,O:26,U:19,M:30}[m]||34,Hh={A:52,E:30,O:48,U:30,M:14}[m]||36,h=10+Hh*op,w=Wd*(.85+.15*op),top=-10,p=new Path2D();
    if(m==='O'||m==='U')p.ellipse(0,top+h/2,w,h/2+3,0,0,7);else{p.moveTo(-w,top);p.quadraticCurveTo(0,top-7,w,top-3);p.bezierCurveTo(w*.9,top+h*.75,w*.45,top+h,0,top+h);p.bezierCurveTo(-w*.55,top+h,-w*.9,top+h*.65,-w,top)}
    g.fillStyle='#2a070a';g.fill(p);g.save();g.clip(p);if(op>.25){g.fillStyle='#fff';g.fillRect(-w,top-12,w*2,19)}g.fillStyle='#e8433f';g.fill(circ(3,top+h+3,w*.75,h*.42));g.restore();stroke(p,7,INK)}
  g.restore()}
const GEST={rest:[118,-205,'fist'],open:[190,-300,'open'],point:[225,-390,'point'],chest:[30,-290,'open'],fist:[200,-430,'fist'],no:[175,-400,'open'],show:[205,-330,'open'],think:[62,-378,'fist'],both:[205,-450,'open']};
// pies en (0,0)
function tom(o={}){const R=o.R||GEST.rest,L=o.L||[-200,-285,'grip'],bob=4*Math.sin(T*3);
  // mochila
  cel(P('M-150 -375 C-190 -360 -195 -220 -160 -190 L-70 -190 L-70 -380Z'),'#3a3b48','#1c1c25',{dx:18,dy:-12,lw:8});
  // piernas y zapatillas
  tube('M-42 -190 Q-55 -110 -64 -28',30);tube('M42 -190 Q56 -110 64 -28',30);
  for(const[x,s]of[[-66,-1],[66,1]]){g.save();g.translate(x,-14);g.scale(s,1);cel(P('M-30 -26 C0 -40 30 -20 62 -12 C78 -6 76 18 56 18 L-30 18Z'),'#565a6b','#2c2f3b',{dx:10,dy:-8,lw:7});stroke('M-28 10H64',9,'#fff');stroke('M0 -22l20 10M14 -26l20 12',4,'#fff');g.restore()}
  cel(P('M-84 -215 H84 L88 -170 Q45 -150 8 -170 L0 -188 L-8 -170 Q-45 -150 -88 -170Z'),'#3d4257','#22253a',{dx:14,dy:-10,lw:8});
  g.save();g.translate(0,bob);
  // sudadera
  const hood=P('M-96 -390 C-50 -420 50 -420 96 -390 C118 -330 112 -250 104 -200 Q0 -180 -104 -200 C-112 -250 -118 -330 -96 -390Z');cel(hood,'#4a4b5a','#1d1e28',{dx:34,dy:-16,lw:9,lite:'rgba(190,190,230,.35)'});
  cel(P('M-50 -404 L0 -318 L50 -404 Q0 -385 -50 -404Z'),'#ffffff','#d5d0e4',{dx:8,dy:-6,lw:6});
  stroke('M-58 -270 Q0 -256 58 -270 L66 -220 Q0 -206 -66 -220Z',6,'#14151d');stroke('M-22 -358V-300M22 -358V-300',8,'#f4f2fb');
  stroke('M-84 -388 Q-70 -300 -78 -210M84 -388 Q70 -300 78 -210',20,'#17171f');
  // brazos
  const arm=(sx,sy,[x,y,sh],side)=>{const cx=(sx+x)/2+side*55,cy=Math.max(sy,y)+45;tube(`M${sx} ${sy} Q${cx} ${cy} ${x} ${y}`,28);
    stroke(`M${sx} ${sy} Q${(sx+cx)/2} ${(sy+cy)/2} ${(sx+2*cx+x)/4} ${(sy+2*cy+y)/4}`,46,'#2b2c38');return[Math.atan2(y-cy,x-cx),x,y,sh]};
  if(o.bill!==false){arm(-80,-365,L,-1);bill(L[0]-44,L[1]-36,-.2+.03*Math.sin(T*2));hand(L[0],L[1],'fist',0)}else{const a=arm(-80,-365,L,-1);hand(a[1],a[2],a[3],a[0])}
  const headDraw=()=>{g.save();g.translate(0,-530+(o.nod||0));g.rotate(o.tilt||0);head(o);g.restore()};
  const front=R[2]==='fist'&&R[0]<90;
  if(front)headDraw();const a=arm(80,-365,R,1);hand(a[1],a[2],a[3],a[3]==='point'?a[0]-.1:a[0]);if(!front)headDraw();
  g.restore()}
