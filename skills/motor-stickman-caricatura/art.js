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
function sky(){g.fillStyle=lg(0,0,0,800,'#1463d6','#3f9cf0','#a9e0ff');g.fillRect(0,0,1920,1080);
  const col=['#ff3b3b','#ff8c1a','#ffd91a','#4ccf3c','#1fb6f0','#3d5cf5','#8a3ff0'];g.save();g.globalAlpha=.92;g.filter='blur(2px)';col.forEach((k,i)=>{g.beginPath();g.arc(330,900,860-i*27,3.5,5.95);g.lineWidth=29;g.strokeStyle=k;g.stroke()});g.restore();
  cloud(90,420,1.25,'#ffffff','#c3dcf6');cloud(330,560,.8,'#eef6ff','#b9d2f0');cloud(900,520,.9,'#eef6ff','#b9d2f0');
  for(const[x,y,s]of[[1380,40,1.5],[1640,110,1.7],[1900,60,1.5],[1180,-30,1.1],[1520,-20,1.6]])cloud(x,y,s,'#46557f','#2a3458');
}
function land(){const hill=(y,a,c1,c2)=>{const p=new Path2D();p.moveTo(-20,1100);for(let x=-20;x<=1960;x+=30)p.lineTo(x,y+55*Math.sin(x/210+a)+25*Math.sin(x/77+a*2));p.lineTo(1960,1100);g.fillStyle=lg(0,y-80,0,y+220,c1,c2);g.fill(p)};
  hill(720,1,'#8fb7c9','#7fa2b0');hill(790,3.2,'#86ac4a','#4f7a2c');
  for(let i=0;i<70;i++){const x=rnd(i)*1900,y=800+rnd(i+5)*90,r=18+30*rnd(i+9);cel(circ(x,y,r,r*.8),'#5f9136','#3f6a24',{dx:8,dy:-7,lw:0})}
  g.fillStyle=lg(0,870,0,1080,'#f2a843','#a8601f');g.fill(P('M0 900 Q300 862 700 892 T1400 880 T1920 896 V1080 H0Z'));
  for(let i=0;i<120;i++){const x=rnd(i+40)*1920,y=915+rnd(i+80)*165,r=4+13*rnd(i+2)*rnd(i+3);cel(circ(x,y,r*1.5,r),'#d99442','#8a4c18',{dx:4,dy:-3,lw:0})}}
function plank(p,y0,y1,seed){cel(p,lg(0,y0,0,y1,'#f7b04a','#c9731f'),'#9a520f',{dx:6,dy:-9,lw:4,lite:'rgba(255,225,150,.55)'})}
function beam(x1,y1,x2,y2,w){const a=Math.atan2(y2-y1,x2-x1),nx=-Math.sin(a)*w/2,ny=Math.cos(a)*w/2;cel(poly([[x1+nx,y1+ny],[x2+nx,y2+ny],[x2-nx,y2-ny],[x1-nx,y1-ny]]),'#c97c2a','#86470f',{dx:7,dy:-4,lw:4});stroke(`M${x1} ${y1}L${x2} ${y2}`,2,'rgba(80,35,0,.35)')}
function ark(sea){
  const hull=P('M760 560 C900 420 1150 300 1330 205 L1760 215 C1860 350 1850 640 1760 830 L1180 850 C960 820 820 720 760 560Z');
  cel(hull,'#e8962f','#9c530f',{dx:30,dy:-24,lw:8});g.save();g.clip(hull);
  for(let i=0;i<13;i++){const t=i*52;const p=P(`M740 ${520+t*.55} C1000 ${330+t*.8} 1350 ${190+t} 1880 ${215+t} L1880 ${262+t} C1350 ${238+t} 1000 ${378+t*.8} 740 ${566+t*.55}Z`);plank(p,200+t,330+t,i);
    for(let k=0;k<9;k++){const x=880+k*115+rnd(i*9+k)*50,y=(i%2?0:14)+(x<1300?330+t*.8+(1300-x)*.35:225+t);g.fillStyle='#5a2c06';g.fill(circ(x,y+12,4.5));stroke(`M${x+40} ${y-6}l5 44`,3,'rgba(80,35,0,.6)')}}
  g.fillStyle=lg(0,600,0,860,'rgba(60,20,0,0)','rgba(60,20,0,.55)');g.fillRect(700,600,1200,300);g.restore();
  cel(P('M752 548 C900 405 1150 285 1330 188 L1772 200 L1778 240 L1335 232 C1160 325 920 440 770 580Z'),'#ffb850','#b0651a',{dx:8,dy:-10,lw:6});
  cel(poly([[1330,70],[1720,75],[1720,205],[1330,200]]),'#e39436','#96500f',{dx:24,dy:-10,lw:7});
  for(let i=1;i<6;i++)stroke(`M1330 ${70+i*23}H1720`,3,'rgba(80,35,0,.55)');for(let i=0;i<4;i++){cel(poly([[1370+i*92,112],[1412+i*92,112],[1412+i*92,166],[1370+i*92,166]]),'#3b1b06','#1f0d02',{dx:6,dy:-6,lw:5})}
  cel(poly([[1285,92],[1520,-6],[1780,96],[1752,120],[1520,32],[1312,116]]),'#b4621d','#6e360a',{dx:10,dy:-10,lw:7});
  for(let i=0;i<16;i++){const x=1310+i*29,y=x<1520?100-(x-1312)*.4:14+(x-1520)*.37;stroke(`M${x} ${y-6}l4 24`,3,'#5a2c06')}
  cel(poly([[1540,420],[1735,420],[1738,720],[1538,720]]),'#d98b30','#8d4a0d',{dx:12,dy:-8,lw:7});cel(poly([[1570,455],[1708,455],[1710,720],[1568,720]]),'#3a1a05','#1c0b01',{dx:20,dy:-20,lw:5});
  if(sea)return;
  const ramp=poly([[1555,715],[1720,715],[1810,950],[1420,950]]);cel(ramp,'#d68a31','#8d4a0d',{dx:16,dy:-10,lw:6});for(let i=1;i<9;i++){const y=715+i*26,k=i*26/235;stroke(`M${1555-135*k} ${y}L${1720+90*k} ${y}`,6,'#6e360a')}
  for(const x of[880,1010,1150,1290]){beam(x-70,880,x+20,560+(1150-x)*.25,30);beam(x+55,870,x-20,600+(1150-x)*.2,22)}
  beam(1800,900,1760,430,36);beam(1880,900,1790,520,26)}
function eye(x,y,r=1){g.fillStyle='#140a04';g.fill(circ(x,y,5*r,7*r));g.fillStyle='#fff';g.fill(circ(x-1.5*r,y-2.5*r,1.8*r))}
function giraffe(x,y,s){g.save();g.translate(x,y);g.scale(s,s);for(const lx of[-50,-10,45,80]){g.save();g.translate(0,-18*WALK*Math.max(0,Math.sin(T*8+lx)));cel(P(`M${lx} 40 L${lx+22} 40 L${lx+18} 190 L${lx+2} 190Z`),'#f0b243','#b67716',{dx:6,dy:0,lw:5});g.fillStyle=INK;g.fillRect(lx,182,20,12);g.restore()}
  const b=P('M-70 20 C-70 -40 0 -50 30 -40 L90 -260 C95 -300 150 -310 175 -285 L215 -250 C230 -225 200 -205 165 -218 L140 -225 L105 -40 C130 0 110 80 30 80 C-40 80 -70 60 -70 20Z');cel(b,'#f7bd4c','#c4831c',{dx:16,dy:-12,lw:6,lite:'rgba(255,235,170,.6)'});
  g.save();g.clip(b);for(let i=0;i<34;i++){const px=-70+rnd(i)*230,py=-270+rnd(i+50)*330;g.fillStyle='#9c5314';g.fill(circ(px,py,13+9*rnd(i+3),11+8*rnd(i+4),rnd(i)*3))}g.restore();g.lineWidth=6;g.strokeStyle=INK;g.stroke(b);
  stroke('M112 -288L104 -325M138 -295L140 -330',9,INK);g.fillStyle='#8a4a10';g.fill(circ(103,-328,9));g.fill(circ(140,-333,9));cel(P('M100 -282 C60 -300 55 -270 98 -262Z'),'#f7bd4c','#c4831c',{dx:4,dy:-3,lw:5});cel(circ(196,-238,30,24,.4),'#f8d9a0','#d5a457',{dx:6,dy:-5,lw:5});eye(152,-265,1.5);g.fillStyle=INK;g.fill(circ(208,-242,4));stroke('M180 -224q14 8 28 -2',4,INK);g.restore()}
function lion(x,y,s){g.save();g.translate(x,y);g.scale(s,s);stroke('M-95 10 C-160 0 -150 -70 -175 -80',14,INK);stroke('M-95 10 C-160 0 -150 -70 -175 -80',7,'#e9a52e');cel(circ(-178,-84,16),'#8a3b10','#5b2306',{dx:4,dy:-4,lw:4});
  for(const lx of[-85,-40,30,68]){g.save();g.translate(0,-14*WALK*Math.max(0,Math.sin(T*9+lx)));cel(P(`M${lx} 20 q-4 45 -2 62 q-8 14 6 16 l30 0 q8 -10 -6 -18 l4 -60Z`),'#f2b23a','#b87716',{dx:6,dy:0,lw:5});g.restore()}
  cel(circ(-20,15,100,58),'#f5b83f','#bd7b17',{dx:14,dy:-14,lw:6,lite:'rgba(255,230,160,.5)'});
  const m=new Path2D();for(let i=0;i<=28;i++){const a=i/28*6.283,r=i%2?82:96,px=60+Math.cos(a)*r,py=-42+Math.sin(a)*r;i?m.quadraticCurveTo(60+Math.cos(a-.11)*(r+14),-42+Math.sin(a-.11)*(r+14),px,py):m.moveTo(px,py)}cel(m,'#a84a12','#6a2a06',{dx:16,dy:-14,lw:6,lite:'rgba(240,140,60,.45)'});
  for(const ex of[22,112]){cel(circ(ex,-98,20),'#f5b83f','#bd7b17',{dx:4,dy:-4,lw:5})}cel(circ(68,-40,56,60),'#fac553','#cf9026',{dx:12,dy:-10,lw:5});cel(P('M60 -22 C60 -48 122 -48 122 -20 C122 8 62 10 60 -22Z'),'#ffe2a6','#e0b063',{dx:7,dy:-6,lw:4});
  eye(56,-58,1.7);eye(96,-58,1.7);stroke('M44 -76l24 4M108 -76l-22 4',5,INK);cel(P('M80 -36 q14 -8 28 0 q-6 16 -14 16 q-8 0 -14 -16Z'),'#6a2a12','#3c1204',{dx:4,dy:-3,lw:3});stroke('M94 -20v10q-12 10 -24 2M94 -10q12 10 22 0',4,INK);g.restore()}
function elephant(x,y,s){g.save();g.translate(x,y);g.scale(s,s);const G=['#a3a8b8','#6b7085'];for(const lx of[-110,-55,35,80]){g.save();g.translate(0,-14*WALK*Math.max(0,Math.sin(T*6+lx)));cel(P(`M${lx} 0 h55 l4 115 q-30 14 -62 0Z`),G[0],G[1],{dx:12,dy:0,lw:6});g.restore()}
  cel(circ(-30,-30,135,100),G[0],G[1],{dx:22,dy:-20,lw:7,lite:'rgba(225,230,245,.45)'});cel(P('M60 -90 C60 -170 190 -170 195 -85 C200 -30 185 0 190 50 C195 95 230 90 235 70 C252 90 225 130 185 118 C140 105 150 40 135 5 C90 15 60 -30 60 -90Z'),G[0],G[1],{dx:16,dy:-14,lw:7,lite:'rgba(225,230,245,.4)'});
  cel(P('M75 -125 C-10 -175 -20 -30 50 -5 C100 10 125 -90 75 -125Z'),'#9ca1b2','#666a80',{dx:14,dy:-10,lw:6});cel(P('M140 -15 C150 35 190 40 215 20 C190 20 170 0 170 -22Z'),'#fff6e2','#d8c7a2',{dx:6,dy:-5,lw:5});eye(143,-78,1.6);stroke('M125 -98q18 -10 36 2',5,INK);for(const k of[20,48,76])stroke(`M150 ${k}q14 6 30 0`,3,'rgba(50,50,70,.6)');g.restore()}
function zebra(x,y,s){g.save();g.translate(x,y);g.scale(s,s);const leg=lx=>{g.save();g.translate(0,-14*WALK*Math.max(0,Math.sin(T*9+lx)));const p=P(`M${lx} 10 h24 l-4 100 h-16Z`);cel(p,'#fff','#c9cbd6',{dx:6,dy:0,lw:5});for(let i=1;i<6;i++)stroke(`M${lx+3} ${18+i*16}h18`,7,'#1a1a1f');g.fillStyle=INK;g.fillRect(lx+2,104,20,14);g.restore()};[-60,-28,28,56].forEach(leg);
  const b=P('M-75 -10 C-75 -60 -10 -65 30 -50 L60 -130 C70 -165 110 -170 125 -150 L170 -110 C180 -85 150 -70 120 -92 L105 -90 L85 -30 C105 0 80 45 0 45 C-60 45 -75 25 -75 -10Z');cel(b,'#ffffff','#c2c5d2',{dx:14,dy:-12,lw:0});
  g.save();g.clip(b);for(let i=0;i<14;i++)stroke(`M${-80+i*19} -75q18 40 -4 130`,9,'#1a1a1f');for(let i=0;i<5;i++)stroke(`M45 ${-150+i*22}l80 24`,8,'#1a1a1f');g.restore();g.lineWidth=6;g.strokeStyle=INK;g.stroke(b);
  stroke('M45 -60Q55 -150 100 -168',16,'#1a1a1f');cel(P('M85 -158 l-4 -40 l26 28Z'),'#fff','#aaa',{dx:3,dy:-3,lw:5});cel(circ(158,-100,24,19,.4),'#4a4650','#2a2730',{dx:4,dy:-4,lw:4});eye(112,-128,1.4);stroke('M-72 -5q-30 20 -24 65',9,INK);g.restore()}
function limb(d,w){stroke(d,w,'#140b07');g.save();g.translate(-3,-5);stroke(d,w*.22,'rgba(255,255,255,.14)');g.restore()}
function noah(o={}){const m=o.m||'M',open_=o.o||0,pose=o.pose||'';g.save();
  g.fillStyle='rgba(70,30,0,.35)';g.fill(circ(640,1022,240,30));
  stroke('M352 1010 C356 750 362 520 350 345 C345 270 420 250 432 310 C438 345 405 362 392 340',34,INK);stroke('M352 1010 C356 750 362 520 350 345 C345 270 420 250 432 310 C438 345 405 362 392 340',22,'#8a4a1c');stroke('M346 990 C350 750 355 520 344 345',5,'#c07a35');
  limb('M560 920 L525 1010',38);limb('M710 920 L735 1012',38);cel(circ(505,1014,52,22),'#22130c','#0d0604',{dx:6,dy:-8,lw:5});cel(circ(762,1015,55,22),'#22130c','#0d0604',{dx:6,dy:-8,lw:5});
  // velo (parte de atras)
  cel(P('M520 250 C440 340 450 470 345 570 C330 600 420 615 470 590 C520 600 570 560 600 520 L640 300Z'),'#eccb86','#b98a45',{dx:30,dy:-16,lw:7,lite:'rgba(255,240,200,.5)'});
  stroke('M500 420q-30 90 -110 150M545 440q-25 80 -80 130',5,'rgba(130,85,30,.5)');
  // tunica
  const robe=P('M560 500 C590 470 700 470 735 500 C750 640 790 790 850 935 C760 965 690 940 650 955 C590 975 500 965 450 940 C520 800 545 640 560 500Z');cel(robe,'#f3d596','#c29550',{dx:38,dy:-14,lw:7,lite:'rgba(255,245,210,.55)'});
  g.save();g.clip(robe);cel(P('M640 690 C625 800 600 890 590 1000 L700 1000 C690 880 680 790 668 690Z'),'#dcae5e','#a9782f',{dx:14,dy:0,lw:5});stroke('M560 760q-25 90 -55 150M735 750q20 90 55 150M610 560q-5 50 -25 90',6,'rgba(140,90,30,.45)');g.restore();
  stroke('M590 500 L660 600 L715 505',8,INK);
  // fajin
  cel(P('M548 640 C610 665 700 660 748 632 L762 692 C700 722 600 722 540 700Z'),'#9a4e22','#63290c',{dx:12,dy:-10,lw:6});cel(P('M588 700 L560 850 L596 862 L632 705Z'),'#8a4019','#57220a',{dx:10,dy:-6,lw:5});stroke('M556 668q90 30 195 -6',5,'#5a250a');
  // brazos y manos
  const HR=o.R||[960,420,'point'],HL=o.L||[362,503,'grip'];
  const arm=(sx,sy,[x,y,sh],side)=>{const chest=side>0&&x<760;const cx=chest?880:(sx+x)/2+side*25,cy=chest?690:Math.max(sy,y)+55;
    limb(`M${sx} ${sy} Q${cx} ${cy} ${x} ${y}`,34);mitt(x,y,sh,chest?Math.PI+.3:sh==='grip'?0:Math.atan2(y-cy,x-cx)-(y<sy?0:.15),side)};
  if(pose==='hammer'){const k=o.swing||0,hx=900+40*k,hy=380+230*k;arm(575,540,HL,-1);limb(`M722 540 Q860 ${560-60*(1-k)} ${hx} ${hy}`,34);g.save();g.translate(hx,hy);g.rotate(-.5+1.9*k);
      cel(poly([[-12,20],[12,20],[10,-130],[-10,-130]]),'#b8772f','#7a4515',{dx:6,dy:0,lw:5});cel(poly([[-60,-185],[60,-185],[60,-122],[-60,-122]]),'#a9b0bf','#6d7486',{dx:10,dy:-8,lw:6});g.restore();mitt(hx,hy,'grip',0,1)}
  else{arm(575,540,HL,-1);arm(722,540,HR,1)}
  // cabeza
  g.translate(665,440);g.rotate(o.tilt||0);g.translate(-665,-440+(o.nod||0));
  const head=circ(665,300,152,148);cel(head,'#fffdf8','#cfc3d6',{dx:30,dy:-22,lw:9});
  // ojos y cejas
  for(const[ex,ey,rx,ry]of[[690,268,19,30],[762,284,18,29]]){if((T%3.2)<.12){stroke(`M${ex-20} ${ey}q20 14 40 4`,10,'#130a06');continue}g.fillStyle='#130a06';g.fill(circ(ex,ey,rx,ry,-.08));g.fillStyle='#fff';g.fill(circ(ex-6,ey-12,5,8))}
  g.save();g.translate(0,-(o.brow||0));stroke('M655 205 Q695 208 722 236',13,'#130a06');stroke('M748 250 Q768 228 798 232',13,'#130a06');g.restore();
  // barba
  const beard=P('M548 318 C575 300 610 330 650 335 C700 330 740 330 775 345 C805 330 815 350 808 380 C815 440 770 470 752 468 C745 505 700 520 685 505 C665 525 625 510 618 488 C580 490 560 455 565 432 C540 410 535 360 548 318Z');
  cel(beard,'#cdc8cc','#8d8792',{dx:22,dy:-16,lw:7,lite:'rgba(255,255,255,.7)'});g.save();g.clip(beard);for(let i=0;i<90;i++){const x=545+rnd(i)*270,y=330+rnd(i+90)*180;stroke(`M${x} ${y}q${8*rnd(i+1)} 18 ${4+14*rnd(i+2)} 38`,1.5+2.5*rnd(i+3),i%3?'rgba(110,102,115,.55)':'rgba(255,255,255,.8)')}g.restore();
  // boca
  g.save();g.translate(708,388);g.rotate(.2);
  if(open_<.1){if(m==='M'&&o.talk){stroke('M-36 4 Q0 14 36 0',9,INK)}else{const p=P('M-42 -6 Q0 30 46 -10 Q0 8 -42 -6Z');g.fillStyle='#2a070a';g.fill(p);stroke(p,7,INK)}}
  else{const W_={A:48,E:56,O:32,U:23,M:40}[m]||46,Hh={A:74,E:40,O:66,U:40,M:20}[m]||50,h=10+Hh*open_,w=W_*(.85+.15*open_),top=-14;
    const p=new Path2D();if(m==='O'||m==='U')p.ellipse(0,top+h/2,w,h/2+4,0,0,7);else{p.moveTo(-w,top);p.quadraticCurveTo(0,top-10,w,top-4);p.bezierCurveTo(w*.9,top+h*.75,w*.45,top+h,0,top+h);p.bezierCurveTo(-w*.55,top+h,-w*.9,top+h*.65,-w,top)}
    g.fillStyle='#2a070a';g.fill(p);g.save();g.clip(p);if(open_>.25){g.fillStyle='#fff';g.fillRect(-w,top-14,w*2,24)}g.fillStyle='#e8433f';g.fill(circ(4,top+h+4,w*.75,h*.42));g.restore();stroke(p,7,INK)}
  g.restore();
  stroke('M640 352 Q690 325 712 352 Q745 340 790 372',9,'#8d8792');
  // tocado
  const cap=P('M512 290 C505 150 625 110 690 122 C770 132 815 190 818 262 C770 195 700 170 640 182 C575 195 535 240 512 290Z');cel(cap,'#f3d596','#bd8f48',{dx:22,dy:-14,lw:7,lite:'rgba(255,245,210,.6)'});
  cel(P('M520 252 C560 180 640 148 705 156 C760 164 800 200 815 240 L808 262 C770 208 705 185 645 192 C590 200 550 235 525 280Z'),'#a8581f','#6c2f09',{dx:8,dy:-8,lw:6});stroke('M532 252C580 190 700 160 800 230',4,'#d9853c');
  cel(P('M520 270 C480 330 495 420 440 500 C500 500 545 440 540 380 C538 340 545 300 560 270Z'),'#eccb86','#b98a45',{dx:16,dy:-10,lw:6});g.restore()}
function sign(){g.save();g.translate(250,150);g.rotate(-.05);cel(P('M-215 -118 L-60 -126 L90 -115 L222 -122 L214 -40 L228 20 L216 118 L60 110 L-80 124 L-220 114 L-210 40 L-228 -40Z'),'#eda845','#a9641c',{dx:16,dy:-14,lw:9,lite:'rgba(255,220,140,.7)'});
  for(const y of[-40,40])stroke(`M-222 ${y}Q0 ${y+10} 222 ${y-6}`,5,'#7a420e');for(let i=0;i<16;i++){const x=-195+rnd(i)*360,y=-105+rnd(i+20)*205;stroke(`M${x} ${y}q22 -5 48 2`,2.5,'rgba(100,50,5,.45)')}
  g.textAlign='center';g.fillStyle='#160c05';g.font='900 122px Fredoka, "DejaVu Sans"';g.fillText('NOÉ',0,5);g.font='900 66px Fredoka, "DejaVu Sans"';g.fillText('y el Arca',0,86);g.restore()}
function plant(x,y,s){g.save();g.translate(x,y);g.scale(s,s);for(let i=0;i<9;i++){const a=-2.7+i*.3;cel(P(`M0 0 Q${Math.cos(a-.25)*60} ${Math.sin(a-.25)*60} ${Math.cos(a)*110} ${Math.sin(a)*110} Q${Math.cos(a+.25)*60} ${Math.sin(a+.25)*60} 0 0Z`),'#62a82f','#376f17',{dx:6,dy:-5,lw:4})}g.restore()}

function deer(x,y,s){g.save();g.translate(x,y);g.scale(s,s);for(const lx of[-45,-18,28,50]){g.save();g.translate(0,-14*WALK*Math.max(0,Math.sin(T*9+lx)));cel(poly([[lx,10],[lx+17,10],[lx+13,110],[lx+5,110]]),'#d9822b','#9a5210',{dx:5,dy:0,lw:5});g.fillStyle=INK;g.fillRect(lx+3,100,14,13);g.restore()}
  const b=P('M-70 0 C-70 -45 -10 -50 30 -40 L50 -100 C62 -135 112 -132 118 -100 L150 -78 C160 -55 125 -45 100 -62 L85 -20 C98 15 70 40 0 40 C-50 40 -70 25 -70 0Z');cel(b,'#e8922f','#a95a12',{dx:14,dy:-12,lw:6,lite:'rgba(255,215,150,.6)'});
  for(let i=0;i<9;i++){g.fillStyle='#fff3da';g.fill(circ(-50+rnd(i)*100,-25+rnd(i+5)*35,5))}stroke('M70 -122 L55 -185 M62 -155 L35 -170 M58 -170 L72 -200 M95 -125 L112 -190 M105 -160 L135 -172 M110 -180 L95 -205',9,'#5a2c06');cel(circ(55,-112,13,26,-.8),'#e8922f','#a95a12',{dx:4,dy:-3,lw:4});eye(98,-98,1.3);g.fillStyle=INK;g.fill(circ(146,-76,8));g.restore()}

function mitt(x,y,sh,a,side){const dark='#1d100a';g.save();g.translate(x,y);
  if(sh!=='grip'&&sh!=='fist'){g.rotate(a);const F={open:[[-.55,48],[-.18,56],[.18,54],[.52,44]],point:[[0,74]],two:[[-.3,66],[.22,66]],three:[[-.42,62],[0,68],[.42,62]]}[sh]||[];
    for(const[an,l]of F)stroke(`M0 0L${Math.cos(an)*(l+14)} ${Math.sin(an)*(l+14)}`,21,dark);stroke(`M0 0L14 ${-side*46}`,20,dark)}
  cel(circ(0,0,34,32),dark,'#0a0402',{dx:8,dy:-8,lw:4});if(sh==='grip'||sh==='fist')stroke('M-22 -10q22 -10 44 4M-20 10q20 -6 40 4',5,'#4a3020');g.restore()}
