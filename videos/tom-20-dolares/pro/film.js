var T=0,WALK=0;
const INK='#2a1408';
const lg=(x0,y0,x1,y1,...s)=>{const G=g.createLinearGradient(x0,y0,x1,y1);s.forEach((v,i)=>G.addColorStop(i/(s.length-1),v));return G};
const P=d=>new Path2D(d);
const poly=pts=>{const p=new Path2D();pts.forEach((q,i)=>i?p.lineTo(...q):p.moveTo(...q));p.closePath();return p};
const circ=(x,y,rx,ry=rx,a=0)=>{const p=new Path2D();p.ellipse(x,y,rx,ry,a,0,7);return p};
// sombreado tipo caricatura: base, sombra al lado contrario de la luz, brillo y contorno
function cel(p,base,shade,o={}){const{dx=18,dy=-14,lw=6,lite}=o;g.save();g.clip(p);g.fillStyle=shade;g.fill(p);g.translate(dx,dy);g.fillStyle=base;g.fill(p);g.restore();
  if(lite){g.save();g.clip(p);g.translate(-dx*.55,-dy*.55);g.lineWidth=Math.abs(dx)*.7;g.strokeStyle=lite;g.stroke(p);g.restore()}
  if(lw){g.lineWidth=lw;g.strokeStyle=INK;g.lineJoin='round';g.stroke(p)}}
function stroke(d,w,col){g.lineWidth=w;g.strokeStyle=col;g.lineCap='round';g.lineJoin='round';g.stroke(typeof d==='string'?P(d):d)}
function cloud(x,y,s,a,b){g.save();g.translate(x,y);g.scale(s,s);const L=[[-150,20,70],[-70,-25,95],[40,-45,110],[140,-5,82],[60,30,80],[-60,35,78]];g.fillStyle=b;for(const[px,py,r]of L)g.fill(circ(px,py+16,r));g.fillStyle=a;for(const[px,py,r]of L)g.fill(circ(px-6,py-6,r*.9));g.restore()}
const c=document.getElementById('c'),W=1920,H=1080;var g=c.getContext('2d');
const cl=x=>Math.max(0,Math.min(1,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},lp=(a,b,k)=>a+(b-a)*k,out=x=>1-(1-cl(x))**4;
const rnd=i=>{const s=Math.sin(i*91.7+13.1)*43758.5453;return s-Math.floor(s)};
const slam=x=>{if(x<0)return 0;x=cl(x/.22);return x<1?3-2*out(x):1};
const layer=fn=>{const cv=document.createElement('canvas');cv.width=1920;cv.height=1080;const old=g;g=cv.getContext('2d');fn();g=old;return cv};
const lit=cv=>{const q=cv.getContext('2d');q.globalCompositeOperation='source-atop';
  let G=q.createLinearGradient(750,150,1900,950);G.addColorStop(0,'rgba(255,215,120,.24)');G.addColorStop(.42,'rgba(255,190,90,0)');G.addColorStop(1,'rgba(25,15,75,.55)');q.fillStyle=G;q.fillRect(0,0,1920,1080);
  G=q.createLinearGradient(0,560,0,880);G.addColorStop(0,'rgba(40,10,0,0)');G.addColorStop(1,'rgba(40,10,30,.4)');q.fillStyle=G;q.fillRect(0,0,1920,1080);return cv};
const buf=()=>{const v=document.createElement('canvas');v.width=1920;v.height=1080;return v};
const CH=buf(),RIM=buf();
function shadow(x,y,rx){g.save();g.translate(x,y);g.scale(1,.18);const G=g.createRadialGradient(0,0,0,0,0,rx);G.addColorStop(0,'rgba(45,18,10,.6)');G.addColorStop(1,'rgba(45,18,10,0)');g.fillStyle=G;g.beginPath();g.arc(0,0,rx,0,7);g.fill();g.restore()}
function rays(){g.save();g.globalCompositeOperation='screen';for(let i=0;i<6;i++){const a=.18+i*.17+.025*Math.sin(T*.8+i*2),w=.035+.02*rnd(i);const G=g.createRadialGradient(40,80,100,40,80,1700);G.addColorStop(0,`rgba(255,230,150,${.11+.04*Math.sin(T*1.7+i)})`);G.addColorStop(1,'rgba(255,230,150,0)');
    g.beginPath();g.moveTo(40,80);g.arc(40,80,1800,a-w,a+w);g.fillStyle=G;g.fill()}g.restore()}
function grade(){g.save();g.globalCompositeOperation='soft-light';let G=g.createLinearGradient(0,0,1920,400);G.addColorStop(0,'rgba(255,180,60,.55)');G.addColorStop(.55,'rgba(255,200,120,.2)');G.addColorStop(1,'rgba(40,70,190,.7)');g.fillStyle=G;g.fillRect(0,0,1920,1080);
  g.globalCompositeOperation='source-over';G=g.createRadialGradient(800,500,520,960,540,1250);G.addColorStop(0,'rgba(20,8,35,0)');G.addColorStop(1,'rgba(20,8,35,.48)');g.fillStyle=G;g.fillRect(0,0,1920,1080);
  if(T%2.6<.12){g.globalCompositeOperation='screen';G=g.createRadialGradient(1700,0,0,1700,0,1300);G.addColorStop(0,`rgba(180,210,255,${.7*(1-(T%2.6)/.12)})`);G.addColorStop(1,'rgba(180,210,255,0)');g.fillStyle=G;g.fillRect(0,0,1920,1080)}g.restore()}
function txt(s,x,y,size,col,k,rot=0){if(k<=0)return;const j=Math.max(0,k-1)*22;g.save();g.translate(x+j*Math.sin(T*90),y-Math.max(0,k-1)*130+j*Math.cos(T*77));g.rotate(rot);g.scale(k,k);g.globalAlpha=cl(2.2-k*.6);g.font=`italic 900 ${size}px "DejaVu Sans"`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
  const w=g.measureText(s).width;if(w>1780)g.scale(1780/w,1780/w);g.lineWidth=size*.26;g.strokeStyle='#0b0612';g.strokeText(s,10,12);g.strokeText(s,0,0);g.fillStyle=col;g.fillText(s,0,0);g.restore()}
function band(y,h,col,k,rot=-.05){if(k<=0)return;g.save();g.translate(960,y);g.rotate(rot);g.fillStyle=col;const w=2200*out(k);g.fillRect(-1100,-h/2,w,h);g.fillStyle='rgba(255,255,255,.5)';g.fillRect(-1100+w-40,-h/2,40,h);g.restore()}
function speed(k,col='255,255,255'){for(let i=0;i<70;i++){const a=rnd(i)*6.283,r=560+rnd(i+1)*260-200*rnd(i+Math.floor(k*30)),w=.008+.012*rnd(i+2);g.beginPath();g.moveTo(960+Math.cos(a)*r*1.25,540+Math.sin(a)*r*.8);g.lineTo(960+Math.cos(a-w)*1500,540+Math.sin(a-w)*1500);g.lineTo(960+Math.cos(a+w)*1500,540+Math.sin(a+w)*1500);g.fillStyle=`rgba(${col},${.55*rnd(i+4)})`;g.fill()}}
function limb(d,w){stroke(d,w,'#140b07');g.save();g.translate(-3,-5);stroke(d,w*.22,'rgba(255,255,255,.14)');g.restore()}
// ---------- Tom ----------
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
// ---------- otras personas ----------
const COL=[['#8a5a34','#5a3518'],['#e0604a','#a13426'],['#42b36c','#24754a'],['#9463d0','#5e3a96'],['#eeac28','#b07408'],['#30a8a8','#16706f'],['#d05090','#94285f'],['#7a8b44','#4e5c24'],['#4a86e0','#2a55a0'],['#607088','#3a455a']];
function person(x,y,s,i,happy){const[c,cs]=COL[i%10];g.save();g.translate(x,y+4*Math.sin(T*2.2+i));g.scale(s,s);
  cel(P('M-110 0 C-125 -190 -70 -240 0 -240 C70 -240 125 -190 110 0Z'),c,cs,{dx:28,dy:-18,lw:9,lite:'rgba(255,230,190,.35)'});
  g.translate(0,-300);cel(circ(0,0,98,94),WH,WS,{dx:22,dy:-18,lw:9});
  for(const ex of[-34,34]){g.fillStyle='#140a04';g.fill(circ(ex,happy?-2:8,13,19));g.fillStyle='#fff';g.fill(circ(ex-4,happy?-9:1,5))}
  stroke(happy?'M-54 -34Q-34 -52 -14 -36M14 -36Q34 -52 54 -34':'M-56 -22L-14 -40M14 -40L56 -22',10,INK);
  if(happy){const m=P('M-34 30Q0 92 34 30Q0 46 -34 30Z');g.fillStyle='#5a0d14';g.fill(m);stroke(m,7,INK)}else stroke('M-28 56Q0 32 28 56',9,INK);
  if(i===0){cel(P('M-84 20Q-72 130 0 142Q72 130 84 20Q40 66 0 40Q-40 66 -84 20Z'),'#d6d3dc','#98929f',{dx:18,dy:-12,lw:7});stroke('M-30 48Q0 30 30 48',12,'#98929f');
    cel(P('M-104 -36 Q-100 -140 0 -142 Q100 -140 104 -36 Q0 -78 -104 -36Z'),'#b4621d','#6e360a',{dx:14,dy:-12,lw:8});stroke('M-102 -46Q0 -86 102 -46',20,'#8a4512')}
  else if(i%3===1)cel(P('M-100 -10Q-112 -122 0 -118Q112 -122 100 -10Q70 -74 0 -78Q-70 -74 -100 -10Z'),'#6a3f22','#40230e',{dx:14,dy:-12,lw:8});
  else if(i%3===2){cel(P('M-100 -30Q-96 -130 0 -128Q96 -130 100 -30Z'),c,cs,{dx:14,dy:-12,lw:8});stroke('M-102 -34H142',18,cs)}
  else cel(P('M-92 -46L-78 -122L-38 -96L-4 -144L32 -96L76 -124L92 -46Q0 -92 -92 -46Z'),'#3a3a46','#1c1c24',{dx:10,dy:-10,lw:8});
  g.restore()}
// ---------- escenario ----------
function street(){g.fillStyle=lg(0,0,0,760,'#1668d8','#47a4f2','#ffe3b0');g.fillRect(0,0,1920,1080);
  cloud(260,170,1,'#ffffff','#c3dcf6');cloud(1120,130,.75,'#fff4e6','#cfd6ee');cloud(1650,260,1.1,'#fff4e6','#c9cfe8');
  const house=(x,w,h,a,b)=>{const y=820-h;cel(poly([[x,y],[x+w,y],[x+w,830],[x,830]]),a,b,{dx:42,dy:0,lw:6});cel(poly([[x-14,y-26],[x+w+14,y-26],[x+w+14,y+6],[x-14,y+6]]),b,'#4a2b2a',{dx:8,dy:-8,lw:6});
    for(let r=0;r<Math.floor((h-90)/110);r++)for(let k=0;k<Math.floor((w-40)/100);k++){const wx=x+40+k*100,wy=y+45+r*110;cel(poly([[wx,wy],[wx+52,wy],[wx+52,wy+66],[wx,wy+66]]),(k+r)%3?'#7fc0e8':'#ffd98a',(k+r)%3?'#3f7fae':'#c9902f',{dx:14,dy:-10,lw:5});stroke(`M${wx+26} ${wy}v66`,4,INK)}};
  house(-40,330,610,'#f0a85c','#b56a2c');house(300,290,450,'#f4d9a8','#c49a64');house(600,250,540,'#8fbcd0','#557f9a');house(860,300,390,'#e9837a','#ac4a47');house(1170,330,560,'#f7c873','#bd8a3a');house(1510,450,470,'#c9906a','#8d5a3c');
  g.fillStyle=lg(0,825,0,1080,'#e9b77a','#a8703f');g.fillRect(0,825,1920,255);stroke('M0 826H1920',9,INK);stroke('M0 872H1920',5,'rgba(90,45,15,.5)');
  for(let x=-200;x<2100;x+=190)stroke(`M${x+130} 874L${x-30} 1080`,4,'rgba(90,45,15,.35)');
  const tree=(x,y,s)=>{g.save();g.translate(x,y);g.scale(s,s);cel(poly([[-20,0],[20,0],[13,-190],[-13,-190]]),'#a86a34','#6e3f18',{dx:10,dy:0,lw:6});cloud(0,-250,.95,'#7ccb46','#3f7a22');g.restore()};
  tree(330,850,.95);tree(1480,850,1);
  g.save();g.translate(770,840);stroke('M0 0V-330',16,'#242a36');cel(circ(0,-346,30,26),'#ffe9a8','#d9a93a',{dx:8,dy:-8,lw:7});g.restore()}
// ---------- objetos ----------
function sneaker(x,y,s,a){g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);
  cel(P('M-170 20 C-165 -60 -120 -112 -70 -100 L-25 -58 L45 -32 C100 -22 160 -8 176 32 L170 62 H-170Z'),'#f0343c','#a50f1e',{dx:24,dy:-20,lw:9,lite:'rgba(255,190,190,.6)'});
  cel(P('M-118 -20C-44 -8 22 14 76 54L-30 56C-60 34 -92 2 -118 -20Z'),'#fff','#d5d0e4',{dx:10,dy:-8,lw:6});cel(P('M-176 54H176Q180 94 140 94H-148Q-180 90 -176 54Z'),'#fff','#cfc9dd',{dx:12,dy:-14,lw:8});
  stroke('M-40 -54l40 -14M-14 -40l40 -14M14 -26l38 -12',10,'#fff');g.restore()}
function sack(x,y,label,c,cs,s){g.save();g.translate(x,y);g.scale(s,s);cel(P('M-80 -90 Q0 -125 80 -90 Q105 20 88 100 Q0 122 -88 100 Q-105 20 -80 -90Z'),c,cs,{dx:22,dy:-16,lw:8,lite:'rgba(255,255,230,.5)'});cel(P('M-62 -96L-46 -138Q0 -118 46 -138L62 -96Q0 -118 -62 -96Z'),c,cs,{dx:10,dy:-8,lw:7});
  g.fillStyle='#2a1408';g.textAlign='center';g.textBaseline='middle';g.font='900 34px "DejaVu Sans"';g.fillText(label,0,10);for(let i=0;i<14;i++){g.fillStyle=cs;g.fill(circ(-55+rnd(i)*110,50+rnd(i+9)*40,7,4,rnd(i)*3))}g.restore()}
function board(x,y,w,h,c,cs){cel(P(`M${x-w/2} ${y-h/2+10}Q${x} ${y-h/2-8} ${x+w/2} ${y-h/2+4}L${x+w/2-8} ${y+h/2}Q${x} ${y+h/2+12} ${x-w/2+6} ${y+h/2-4}Z`),c,cs,{dx:20,dy:-18,lw:10,lite:'rgba(255,240,200,.65)'})}
function say(s,x,y,size,col){g.fillStyle=col;g.textAlign='center';g.textBaseline='middle';g.font=`900 ${size}px "DejaVu Sans"`;g.fillText(s,x,y)}

let PREV={};
function acting(t,P){const C=P.cues;let k=0;while(k+1<C.length&&t>=C[k+1][0])k++;const cur=t>=C[0][0]?C[k][1]:'rest',prev=k?C[k-1][1]:'rest',x=cl((t-C[k][0])/.32),e=x>=1?1:1+2.7*(x-1)**3+1.7*(x-1)**2;
  let w=-9;for(const q of P.words){if(q[1]<=t)w=q[1];else break}const bt=Math.max(0,1-(t-w)/.22);
  const a=GEST[prev],b=GEST[cur],R=[lp(a[0],b[0],e),lp(a[1],b[1],e)-14*bt,x>.35?b[2]:a[2]];if(cur==='no')R[0]+=40*Math.sin(t*15);
  const[m,op]=P.mouth[Math.round(t*30)]||['M',0];const L=cur==='both'&&x>.35?[-215,-440,'open']:undefined;
  return{R,L,m,op,bill:L?false:true,brow:9*bt,nod:9*bt,tilt:.035*Math.sin(t*2.3)+(cur==='chest'?-.07:cur==='think'?.07:0)}}
const chars=fn=>{const main=g,q=CH.getContext('2d');q.clearRect(0,0,1920,1080);g=q;fn();g=main;g.drawImage(CH,0,0);
  const r=RIM.getContext('2d');r.globalCompositeOperation='source-over';r.clearRect(0,0,1920,1080);r.drawImage(CH,0,0);r.globalCompositeOperation='source-in';r.fillStyle='#ffd98a';r.fillRect(0,0,1920,1080);r.globalCompositeOperation='destination-out';r.drawImage(CH,9,7);
  g.save();g.globalCompositeOperation='screen';g.globalAlpha=.55;g.drawImage(RIM,0,0);g.restore()};
function hero(x,y,s,o){shadow(x,y+4,230*s);chars(()=>{g.save();g.translate(x,y);g.scale(s,s);tom(o);g.restore()})}
function bubble(x,y,s,fill,fn){if(s<=0)return;g.save();g.translate(x,y);g.scale(s,s);const L=[[-230,0,120],[-120,-105,135],[60,-125,150],[215,-55,130],[200,75,125],[30,115,140],[-150,95,125]];
  g.fillStyle=INK;for(const[a,b,r]of L)g.fill(circ(a,b,r+16));g.fillStyle='#fff';for(const[a,b,r]of L)g.fill(circ(a,b,r+6));
  const p=new Path2D();for(const[a,b,r]of L){p.moveTo(a+r-14,b);p.arc(a,b,r-14,0,7)}p.rect(-230,-105,445,200);g.save();g.clip(p);g.fillStyle=fill;g.fillRect(-400,-300,800,600);fn();g.restore();g.restore()}
const dots=(pts,k)=>{for(const[x,y,r]of pts)if(k>0)cel(circ(x,y,r*cl(k)),'#fff','#cfd6ee',{dx:6,dy:-6,lw:8})};
function dreamArt(){const G=g.createRadialGradient(0,0,20,0,0,380);G.addColorStop(0,'#fff0a8');G.addColorStop(1,'#f59a35');g.fillStyle=G;g.fillRect(-400,-300,800,600);
  for(let i=0;i<14;i++){const a=i*.449+T*.3;g.beginPath();g.moveTo(0,0);g.arc(0,0,500,a,a+.18);g.fillStyle='rgba(255,255,255,.18)';g.fill()}
  sneaker(-40,50,1.25,-.14+.05*Math.sin(T*4));g.save();g.translate(185,-105);g.rotate(.1+.04*Math.sin(T*5));cel(poly([[-105,-85],[105,-85],[105,65],[0,95],[-105,65]]),'#e11d2e','#8f0a17',{dx:14,dy:-12,lw:8});say('OFERTA',0,-40,42,'#fff');say('$20',0,28,86,'#ffd814');g.restore()}
function sadArt(){g.fillStyle=lg(0,-260,0,260,'#c7cbe0','#8e8aa8');g.fillRect(-400,-300,800,600);for(let i=0;i<10;i++)person(-260+(i%5)*130,-5+Math.floor(i/5)*175,.4,i,false)}
const ITEMS=[['ARROZ','2 libras',2.23],['FRIJOLES','1 libra',1.62],['POLLO','4 libras',6.79],['BANANAS','10 unidades',2.26],['AGUA','40 botellas',5.37]];
const SC={
 intro(t,u,n){if(n===1)return SC.decided(t,u);cam2(lp(960,900,sm(u/3)),lp(470,560,sm(u/3)),lp(1.75,1.12,out(u/1.6))+.015*u,()=>{g.drawImage(SKY,0,0);hero(960,1000,1.12,{...POSE,mood:'smile'})});
   const q=word('veinte');txt('$20',1540,330,260,'#7ee04a',slam(t-q),.08);txt('…Y UN SUEÑO',1520,760,90,'#ffd814',slam(t-word('sueño')),-.04);
   const k=slam(u-.5);if(k){g.save();g.translate(360,500);g.scale(k,k);g.rotate(-.05);stroke('M0 60V420',50,INK);stroke('M0 60V420',32,'#b8772f');board(0,0,440,240,'#eda845','#a9641c');say('TOM',0,-35,120,'#160c05');say('20 años',0,62,60,'#160c05');g.restore()}},
 dream(t,u){cam2(lp(960,880,sm(u/2)),540,1.08+.02*u,()=>{g.drawImage(SKY,0,0);dots([[1010,430,34],[950,470,22]],out(u/.3));hero(1400,1000,1.05,{...POSE,mood:'wow',lx:-1});bubble(560,400,1.12*slam(u-.1)*(1+.012*Math.sin(T*3)),'#f59a35',dreamArt)});
   txt('¡A SOLO $20!',600,930-80,100,'#fff',slam(t-word('veinte')),-.05)},
 hunger(t,u){const k=sm((t-word('Un'))/.6),only=word('único');
   if(t<word('Un')){g.filter='saturate(.45) brightness(.7)';cam2(960,560,1.15+.05*u,()=>{g.drawImage(SKY,0,0);hero(620,1000,1.05,{...POSE,mood:'sad',lx:1});shadow(1420,1000,170);chars(()=>person(1420,990,1.15*slam(t-word('algo')),0,false))});g.filter='none';
     const q=word('corazón');if(t>q){const b=1+.14*Math.abs(Math.sin((t-q)*7));g.save();g.translate(960,330);g.scale(slam(t-q)*b,slam(t-q)*b);cel(P('M0 90 C-170 -20 -110 -140 0 -60 C110 -140 170 -20 0 90Z'),'#f0343c','#a50f1e',{dx:18,dy:-16,lw:11,lite:'rgba(255,200,200,.7)'});g.restore()}}
   else if(t<only-.2){const v=t-word('Un');cam2(1420,lp(700,640,sm(v/3)),lp(2.1,1.7,out(v/1.2))+.02*v,()=>{g.drawImage(SKY,0,0);shadow(1420,1000,170);chars(()=>person(1420,990,1.15,0,false))});
     g.fillStyle='rgba(20,8,35,.35)';g.fillRect(0,0,1920,1080);txt('NO HA COMIDO',640,330,100,'#fff',slam(t-word('comido')),-.05);txt('EN TODO EL DÍA',640,470,100,'#ffd814',slam(t-word('todo')),-.05)}
   else{const v=t-only+.2;cam2(960,540,lp(1.5,1,out(v/1.2)),()=>{g.drawImage(SKY,0,0);g.fillStyle='rgba(30,15,60,.35)';g.fillRect(0,0,1920,1080);chars(()=>{for(let i=0;i<10;i++){const a=slam(v-i*.08);if(a)person(330+(i%5)*315,600+Math.floor(i/5)*400,.82*a,i,false)}})});
     txt('SON 10 PERSONAS',960,110,110,'#ffd814',slam(t-only),-.02)}},
 doubt(t,u,n){if(n===2)return SC.choice(t,u);if(n===1)return SC.again(t,u);cam2(960,540,1.04+.012*u,()=>{g.drawImage(SKY,0,0);const k=slam(u-.05),j=slam(u-.3);dots([[700,520,32],[765,570,20]],k);dots([[1220,520,32],[1155,570,20]],j);
     hero(960,1010,.98,{...POSE,mood:'doubt',lx:Math.sin(u*2.4)});bubble(390,350,.82*k,'#f59a35',dreamArt);bubble(1530,350,.82*j,'#a9adc8',sadArt)});
   for(const[x,y,a,d]of[[810,150,-.2,.4],[1110,130,.2,.65]])txt('?',x,y+14*Math.sin(t*4+x),230,'#ffd814',slam(u-d),a);
   const q=word('poco');txt('“ES MUY POCO”',960,880,110,'#ff5a4f',slam(t-q),-.04)},
 plan(t,u){cam2(lp(1000,960,sm(u/2)),540,1.3-.18*out(u/1)+.012*u,()=>{g.drawImage(SKY,0,0);hero(520,1010,1.1,{...POSE,mood:'doubt',lx:1})});
   const k=slam(u-.3);if(k){g.save();g.translate(1340,450);g.scale(k,k);board(0,0,840,620,'#eda845','#a9641c');say('$20',0,-150,200,'#1f5a1a');say('10 PERSONAS',0,50,92,'#160c05');g.restore()}
   txt('¿ALCANZA?',1340,650,110,'#ff5a4f',slam(t-word('cuentas')),-.05);txt('PRECIOS REALES',1340,900,84,'#fff',slam(t-word('precios')),.03)},
 shop(t,u,n){const all=P0.S[P0.K.indexOf('shop')];cam2(960,540,1.04+.01*(t-all),()=>{g.drawImage(SKY,0,0);hero(400,1010,.95,{...POSE,mood:'smile',lx:1})});
   const k=slam(t-all+.05);g.save();g.translate(1240,500);g.scale(k,k);board(0,0,1180,720,'#fff6e0','#e4c992');say('LA COMPRA PARA 10',0,-275,70,'#160c05');stroke('M-520 -215Q0 -200 520 -218',8,'#a9641c');
   let tot=0;ITEMS.forEach(([nm,q,v],i)=>{if(i>=n)return;const nw=i===n-1,v0=nw?t-P0.S[P0.K.indexOf('shop')+i]-.3:9;tot+=v*(nw?cl(v0/.7):1);const a=nw?slam(v0):1;if(!a)return;const y=-150+i*84;
     g.save();g.translate(-430,y);g.scale(a,a);icon(i);g.restore();g.textAlign='left';g.textBaseline='middle';g.fillStyle='#160c05';g.font='900 48px "DejaVu Sans"';g.fillText(nm,-350,y);g.font='700 32px "DejaVu Sans"';g.fillStyle='#7a5a30';g.fillText(q,-20,y+4);
     g.textAlign='right';g.fillStyle='#160c05';g.font='900 56px "DejaVu Sans"';g.fillText('$'+v.toFixed(2),500,y)});
   stroke('M-520 215Q0 228 520 212',8,'#a9641c');say('LLEVAS  $'+tot.toFixed(2),0,285,84,'#1f5a1a');g.restore();
   say('Precios promedio en EE. UU. (BLS). Agua: Walmart',1240,900,34,'#fff')}
};


function chicken(){cel(P('M-60 30C-75 -40 -20 -75 30 -62C85 -45 70 10 20 28C0 34 -18 32 -30 42L-55 66C-75 80 -92 52 -70 48C-80 30 -68 26 -60 30Z'),'#e89a3c','#a35f14',{dx:14,dy:-12,lw:8,lite:'rgba(255,225,160,.7)'})}
function banana(){cel(P('M-70 -16Q-10 55 70 -36Q84 -36 74 -14Q20 90 -78 6Z'),'#ffd92e','#c99a0a',{dx:8,dy:-10,lw:8})}
function bottle(){cel(P('M-24 -50Q-24 -68 -12 -72V-86H12V-72Q24 -68 24 -50V62Q0 72 -24 62Z'),'#c4ecff','#7fbbe0',{dx:12,dy:0,lw:7,lite:'#fff'});cel(poly([[-24,-20],[24,-20],[24,18],[-24,18]]),'#2f86e6','#1a5aa8',{dx:8,dy:0,lw:4})}
const at_=(x,y,s,fn)=>{if(s<=0)return;g.save();g.translate(x,y);g.scale(s,s);fn();g.restore()};
function icon(i){[()=>sack(0,0,'ARROZ','#f6ead0','#cdb78a',.34),()=>sack(0,0,'FRIJOL','#c9533f','#8a2c1e',.34),()=>at_(0,0,.55,chicken),()=>at_(0,0,.55,banana),()=>{at_(-30,4,.4,bottle);at_(30,4,.4,bottle);at_(0,0,.45,bottle)}][i]()}
function plate(x,y,s){at_(x,y,s,()=>{cel(circ(0,0,115,48),'#fff','#c9c4da',{dx:14,dy:-10,lw:8});stroke(circ(0,-4,84,32),4,'#bdb6d2');cel(circ(-34,-12,42,24),'#fffbe8','#d8cfa8',{dx:8,dy:-6,lw:5});cel(circ(26,-16,38,21),'#a23c2c','#621c12',{dx:8,dy:-6,lw:5});at_(22,14,.55,chicken)})}
const dim=a=>{g.fillStyle=`rgba(25,10,55,${a})`;g.fillRect(-60,-60,2040,1200)};
const bg=a=>{g.drawImage(SKY,0,0);if(a)dim(a)};
function burst(x,y,r,col){g.save();g.translate(x,y);g.rotate(T*.5);g.beginPath();for(let j=0;j<28;j++){const a=j*.2244,q=j%2?r*.74:r;g.lineTo(Math.cos(a)*q,Math.sin(a)*q)}g.closePath();g.fillStyle=col;g.fill();g.lineWidth=10;g.strokeStyle=INK;g.stroke();g.restore()}
const nth=(n,k)=>P0.S[P0.K.indexOf(n)+(k||0)];
function crowd(t,t0,feed){for(let i=0;i<10;i++){const a=slam(t-t0-i*.09);if(!a)continue;const x=640+(i%5)*270,y=570+Math.floor(i/5)*390,got=feed&&t>feed+i*.4;person(x,y,.68*a,i,got);
  if(got){const k=slam(t-feed-i*.4);plate(x,y-30,.72*k);at_(x+98,y-95,.62*k,bottle);at_(x-98,y-45,.62*k,banana);if(t-feed-i*.4<.35){const v=(t-feed-i*.4)/.35;g.strokeStyle=`rgba(255,240,120,${1-v})`;g.lineWidth=16;g.beginPath();g.arc(x,y-150,60+200*v,0,7);g.stroke()}}}}
const OPT=[['200 COMIDAS','Feeding America: $1 = 10 comidas',()=>plate(0,0,.9)],['3–4 MOSQUITEROS','Against Malaria Foundation',()=>{cel(P('M0 -80L-105 55H105Z'),'#e2f5ff','#a8d0ea',{dx:14,dy:0,lw:8});stroke('M0 -80V55M-50 -15H50M-80 25H80M0 -80L-45 55M0 -80L45 55',4,'#4a7a96')}],
 ['5–6 BOLSAS','ayuda básica (aproximado)',()=>{stroke('M-36 -34Q-36 -92 0 -92Q36 -92 36 -34',14,INK);cel(poly([[-72,-38],[72,-38],[84,70],[-84,70]]),'#e0a860','#9c6a28',{dx:18,dy:-12,lw:8});stroke('M-26 16H26M0 -10V42',18,'#e11d2e')}],
 ['2 BIBLIAS','vía un ministerio cristiano',()=>{cel(poly([[-66,-86],[66,-86],[66,72],[-66,72]]),'#7a3a22','#46190b',{dx:14,dy:-12,lw:8});cel(poly([[-66,54],[66,54],[66,80],[-66,80]]),'#fff6e2','#d8c7a2',{dx:5,dy:-5,lw:5});stroke('M0 -58V28M-30 -30H30',16,'#ffd814')}]];
Object.assign(SC,{
 total(t,u){cam2(960,540,1.04+.02*u,()=>{bg(.25);hero(380,1010,1.05,{...POSE,mood:'wow',lx:1})});burst(1270,440,470*slam(u-.05),'#ffd814');txt('TOTAL',1270,240,110,'#fff',slam(u-.15),-.05);
   const q=word('Total'),v=18.27*sm((t-q)/1.2);txt('$'+v.toFixed(2),1270,440,230,'#4ddb3c',slam(t-q),-.03);txt('PARA 10 PERSONAS',1270,640,90,'#fff',slam(t-q-.9),.03);txt('¡Y TE SOBRAN $1.73!',1270,820,90,'#ff5a4f',slam(t-word('sobra')),-.04);say('Sin platos desechables ni cocina',960,930,32,'#fff')},
 cook(t,u,n){const t0=nth('cook');cam2(960,lp(600,560,sm(u/3)),1.14+.012*u,()=>{bg(.1);hero(330,1000,1,{...POSE,mood:'smile',lx:1});shadow(1270,1010,620);
     cel(poly([[640,760],[1880,760],[1880,830],[640,830]]),'#c98a44','#8a561f',{dx:20,dy:-14,lw:9});for(const x of[700,1780])cel(poly([[x,830],[x+55,830],[x+55,1010],[x,1010]]),'#a86a34','#6e3f18',{dx:12,dy:0,lw:8});
     at_(880,640,1,()=>{cel(P('M-170 -110H170L150 110Q0 140 -150 110Z'),'#9aa3b8','#5b6276',{dx:34,dy:-14,lw:10,lite:'rgba(255,255,255,.6)'});cel(circ(0,-112,176,38),'#c9cfdd','#8c93a8',{dx:10,dy:-8,lw:9});g.fillStyle='#d97a22';g.fill(circ(0,-116,142,25))});
     for(let i=0;i<4;i++){const v=(t*.8+i/4)%1;g.globalAlpha=.8*(1-v);stroke(`M${790+i*62} ${500-v*200}q40 -40 0 -80q-40 -40 0 -80`,20,'#fff');g.globalAlpha=1}
     for(let i=0;i<10;i++)plate(1190+(i%5)*155,640+Math.floor(i/5)*100,.62*slam(t-t0-.5-i*.22))});
   if(n)txt('DINERO + TIEMPO + MANOS',960,140,100,'#ffd814',slam(u-.1),-.03);else{txt('¡A COCINAR!',960,150,150,'#ffd814',slam(u-.05),-.03)}},
 serve(t,u,n){const t0=nth('serve'),k=Math.max(0,Math.min(10,Math.floor((t-t0-.8)/.4)+1));cam2(960,540,1.02+.008*(t-t0),()=>{bg(.15);chars(()=>crowd(t,t0-3,t0+.8));hero(250,1020,.82,{...POSE,mood:n===2?'wow':'smile',lx:1})});
   if(k)txt(k+' DE 10',960,110,k===10?150:120,k===10?'#7ee04a':'#ffd814',slam(t-t0-.8-(k-1)*.4),-.02);if(n===2)txt('¡CON $20!',960,860,120,'#fff',slam(t-word('zapatillas')),.03)},
 opt(t,u,n){cam2(960,540,1.04,()=>{bg(.3);hero(250,1020,.85,{...POSE,mood:'smile',lx:1})});txt('MÁS OPCIONES CON $20',1110,95,84,'#ffd814',slam(t-nth('opt')),-.02);
   for(let i=0;i<n;i++){const t0=P0.S[P0.K.findIndex((k,j)=>k==='opt'&&P0.N[j]===i+1)],a=slam(t-t0-.15);if(!a)continue;at_(800+(i%2)*660,370+Math.floor(i/2)*380,a*(i===n-1?1+.015*Math.sin(t*9):1),()=>{board(0,0,610,340,i===n-1?'#ffe27a':'#fff6e0',i===n-1?'#e0a820':'#e4c992');at_(0,-58,.95,OPT[i][2]);say(OPT[i][0],0,72,58,'#160c05');say(OPT[i][1],0,128,29,'#5a4020')})}
   say('Cifras según cada organización; pueden cambiar.',1130,945,30,'#fff')},
 cannot(t,u,n){g.save();g.filter='none';cam2(960,540,1.12-.01*u,()=>{bg(.5);hero(420,1010,1.05,{...POSE,mood:'sad',lx:1})});g.restore();txt('CON $20 NO PUEDES…',1160,120,96,'#ff5a4f',slam(u-.05),-.03);
   if(!n){txt('?',1300,480,480,'#ffd814',slam(u-.3),.1*Math.sin(t*4));return}
   ['PAGAR UN ALQUILER','PAGAR UNA OPERACIÓN','ACABAR CON EL HAMBRE'].forEach((s,i)=>{const t0=word(['alquiler','operación','hambre'][i]),a=slam(t-t0+.1);if(!a)return;at_(1260,330+i*200,a,()=>{board(0,0,1000,160,'#fff6e0','#e4c992');say(s,60,4,54,'#160c05');stroke('M-450 -44L-362 44M-362 -44L-450 44',30,INK);stroke('M-450 -44L-362 44M-362 -44L-450 44',20,'#e11d2e')})})},
 again(t,u){cam2(960,500,1.5-.2*out(u)+.03*u,()=>{bg(.45);hero(960,1010,1.05,{...POSE,mood:'sad',lx:Math.sin(u*2)})});txt('¿Y MAÑANA?',960,140,140,'#ffd814',slam(u-.2),-.04)},
 friends(t,u,n){const t0=nth('friends');cam2(960,540,1.02+.006*(t-t0),()=>{bg(.3);chars(()=>{for(let i=0;i<10;i++){const a=slam(t-t0-1-i*.12);if(a)person(150+(i%2)*200,330+Math.floor(i/2)*170,.4*a,i+1,true)}});
     for(let i=0;i<100;i++){const a=slam(t-word0('friends','cien')+1.2-i*.012);if(a)plate(600+(i%10)*136,290+Math.floor(i/10)*66,.54*a)}});
   txt('10 AMIGOS × $20',960,90,100,'#fff',slam(t-t0-.3),-.02);txt('= 100 PLATOS',960,200,110,'#7ee04a',slam(t-word0('friends','cien')),-.02);},
 choice(t,u){cam2(960,540,1.04+.012*u,()=>{bg(.1);dots([[700,520,32],[765,570,20]],slam(u));dots([[1220,520,32],[1155,570,20]],slam(u-.2));hero(960,1010,.98,{...POSE,mood:'doubt',lx:Math.sin(u*2)});bubble(390,350,.82*slam(u-.05),'#f59a35',dreamArt);bubble(1530,350,.82*slam(u-.25),'#a9adc8',sadArt)});txt('VS',960,200,190,'#fff',slam(u-.6),-.08)},
 decided(t,u){cam2(960,lp(560,470,out(u)),1.7-.35*out(u)+.04*u,()=>{bg(0);hero(960,1010,1.1,{...POSE,mood:'smile'})});txt('¡DECIDIDO!',960,130,170,'#ffd814',slam(u-.15),-.05)},
 end(t,u){cam2(960,540,1.04+.012*u,()=>{bg(.2);hero(450,1010,1.1,{...POSE,mood:'doubt',lx:1})});burst(1310,460,500*slam(u-.1),'#ffd814');txt('Y TÚ,',1310,230,130,'#fff',slam(t-word('Y')),-.05);txt('¿QUÉ HARÍAS',1310,420,130,'#fff',slam(t-word('qué')),-.05);txt('CON $20?',1310,640,190,'#4ddb3c',slam(t-word('veinte')),-.04);
   txt('COMENTA 👇',1310,880,96,'#fff',slam(u-3),.03)}
});
function word0(sc,s){const k=P0.K.indexOf(sc),q=P0.words.find(x=>x[3]===k&&x[0].replace(/[¡¿.,:;!?]/g,'').toLowerCase()===s);return q?q[1]:1e9}

let P0,SKY,POSE={},SHAKE=[0,0],PUNCH=1;
const BG=buf();
function cam2(cx,cy,z,fn){z*=PUNCH;const hw=960/z,hh=540/z;cx=Math.max(hw,Math.min(1920-hw,cx));cy=Math.max(hh,Math.min(1080-hh,cy));
  const f=g.filter,tg=BG.getContext('2d'),old=g;g=tg;g.save();g.filter='none';g.clearRect(0,0,1920,1080);g.translate(960,540);g.scale(z,z);g.translate(-cx,-cy);fn();g.restore();g=old;g.drawImage(BG,0,0)}
window.load=async p=>{P0=p;SKY=layer(()=>{street();const G=g.createRadialGradient(60,120,10,60,120,900);G.addColorStop(0,'rgba(255,250,215,.9)');G.addColorStop(.12,'rgba(255,225,140,.45)');G.addColorStop(1,'rgba(255,190,90,0)');g.globalCompositeOperation='screen';g.fillStyle=G;g.fillRect(0,0,1920,1080);g.globalCompositeOperation='source-over'})};
function word(s){const i=CUR,q=P0.words.find(x=>x[3]===i&&x[0].replace(/[¡¿.,:;!?]/g,'').toLowerCase()===s.toLowerCase());return q?q[1]:1e9}
let CUR=0;
window.draw=t=>{const P=P0,{S,END,words,K}=P;let i=0;for(let k=1;k<S.length;k++)if(t>=S[k]-.12)i=k;CUR=i;let f=i;while(f>0&&K[f-1]===K[i])f--;
  const u=t-(f?S[f]-.12:0),hit=cl(1-u/.28),sh=26*hit*hit,cut=f>0;PUNCH=1+.22*hit*hit;T=t;POSE=acting(t,P);
  const bt=(t*104/60)%1,beat=Math.pow(1-bt,6);
  let h=9,hn=0;P.cues.forEach((q,n)=>{if(q[1]!=='rest'&&t>=q[0]+.08&&t-q[0]-.08<h){h=t-q[0]-.08;hn=n}});
  const boom=cl(1-h/.3);PUNCH*=1+.11*boom*boom;
  g.fillStyle='#000';g.fillRect(0,0,1920,1080);const sk=sh+24*boom*boom;g.save();g.translate(960+sk*Math.sin(t*97),540+sk*Math.cos(t*83));g.rotate(.018*boom*(hn%2?1:-1));g.scale(1+.022*beat+.05*boom,1+.022*beat+.05*boom);g.translate(-960,-540);
  SC[K[i]](t,u,P.N[i]);g.restore();rays();
  g.save();g.globalCompositeOperation='source-over';const V=g.createRadialGradient(960,500,600,960,540,1280);V.addColorStop(0,'rgba(20,8,35,0)');V.addColorStop(1,'rgba(20,8,35,.42)');g.fillStyle=V;g.fillRect(0,0,1920,1080);g.restore();
  // subtitulos
  const line=words.filter(x=>x[3]===i);let j=-1;line.forEach((x,k)=>{if(t>=x[1])j=k});
  if(j>=0&&t<line[line.length-1][2]+.3){const a=Math.floor(j/4)*4,gr=line.slice(a,a+4);g.save();g.font='900 66px "DejaVu Sans"';g.textBaseline='middle';const ws=gr.map(x=>g.measureText(x[0]).width),tw=ws.reduce((p,q)=>p+q,0)+26*(gr.length-1);
    let x=960-tw/2;g.lineJoin='round';g.textAlign='left';gr.forEach((q,k)=>{const on=a+k===j,y=1012-(on?10:0);g.lineWidth=20;g.strokeStyle='#0b0612';g.strokeText(q[0],x,y);g.fillStyle=on?(P.W[i]==='t'?'#ffd814':'#5ee7ff'):'#fff';g.fillText(q[0],x,y);x+=ws[k]+26});g.restore()}
  // golpe en cada palabra clave
  if(h<.45){const col=['255,255,255','255,216,20','225,29,46','34,211,238'][hn%4];
    if(h<.16){const k=1-h/.16;g.save();g.globalCompositeOperation='screen';g.globalAlpha=.34*k;g.drawImage(c,36*k,0);g.drawImage(c,-36*k,0);g.restore();
      for(let n=0;n<7;n++){const y=rnd(n+hn*7+Math.floor(t*30))*1040,hh=10+50*rnd(n+3);g.drawImage(c,0,y,1920,hh,(rnd(n+hn+Math.floor(t*30))-.5)*200*k,y,1920,hh)}g.fillStyle=`rgba(${col},${.38*k})`;g.fillRect(0,0,1920,1080)}
    speed(t,col);const k=out(h/.45);for(let j=0;j<16;j++){const a=j*.3927+hn,r=420+780*k;g.save();g.translate(960+Math.cos(a)*r*1.3,540+Math.sin(a)*r*.8);g.rotate(a+h*14);g.globalAlpha=1-k;g.fillStyle=['#ffd814','#e11d2e','#fff','#22d3ee'][j%4];
      if(j%2)g.fillRect(-36,-10,72,20);else{g.beginPath();g.moveTo(0,-32);g.lineTo(28,20);g.lineTo(-28,20);g.fill()}g.restore()}}
  g.save();g.globalAlpha=.35+.65*beat;g.strokeStyle='#ffd814';g.lineWidth=13;for(const[x,y,a,b]of[[34,34,1,1],[1886,34,-1,1],[34,1046,1,-1],[1886,1046,-1,-1]]){g.beginPath();g.moveTo(x+a*(90+40*beat),y);g.lineTo(x,y);g.lineTo(x,y+b*(90+40*beat));g.stroke()}g.restore();
  // capa agresiva en cada cambio de escena
  if(cut){if(u<.2){const k=1-u/.2;for(let n=0;n<12;n++){const y=rnd(n+Math.floor(t*30))*1040,h=12+60*rnd(n+5),dx=(rnd(n+9+Math.floor(t*30))-.5)*220*k;g.drawImage(c,0,y,1920,h,dx,y,1920,h)}g.save();g.globalCompositeOperation='screen';g.globalAlpha=.3*k;g.drawImage(c,28*k,0);g.drawImage(c,-28*k,0);g.restore()}
    if(u<.4)speed(t,['255,255,255','255,216,20','225,29,46'][i%3]);
    if(u<.3){for(let k=0;k<5;k++){const x=lp(-400,2300,out(u/.3))+k*90-200;g.save();g.translate(x,540);g.rotate(.35);g.fillStyle=['#e11d2e','#ffd814','#fff','#7c3aed','#111'][k];g.globalAlpha=1-u/.3;g.fillRect(-35,-900,70,1800);g.restore()}}
    if(u<.1){g.fillStyle=`rgba(255,255,255,${1-u/.1})`;g.fillRect(0,0,1920,1080)}}
  if(t>END-.35){g.fillStyle=`rgba(0,0,0,${cl((t-END+.35)/.35)})`;g.fillRect(0,0,1920,1080)}
};
