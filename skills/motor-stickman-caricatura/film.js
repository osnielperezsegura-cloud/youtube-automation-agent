const c=document.getElementById('c'),W=1920,H=1080;var g=c.getContext('2d');
let P0,SKY,LAND,ARKSEA,ARK,POSE={};
const cl=x=>Math.max(0,Math.min(1,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},lp=(a,b,k)=>a+(b-a)*k,out=x=>1-(1-cl(x))**4;
const rnd=i=>{const s=Math.sin(i*91.7+13.1)*43758.5453;return s-Math.floor(s)};
const slam=x=>{if(x<0)return 0;x=cl(x/.22);return x<1?3-2*out(x):1};
const layer=fn=>{const cv=document.createElement('canvas');cv.width=1920;cv.height=1080;const old=g;g=cv.getContext('2d');fn();g=old;return cv};
const lit=cv=>{const q=cv.getContext('2d');q.globalCompositeOperation='source-atop';
  let G=q.createLinearGradient(750,150,1900,950);G.addColorStop(0,'rgba(255,215,120,.24)');G.addColorStop(.42,'rgba(255,190,90,0)');G.addColorStop(1,'rgba(25,15,75,.55)');q.fillStyle=G;q.fillRect(0,0,1920,1080);
  G=q.createLinearGradient(0,560,0,880);G.addColorStop(0,'rgba(40,10,0,0)');G.addColorStop(1,'rgba(40,10,30,.4)');q.fillStyle=G;q.fillRect(0,0,1920,1080);return cv};
const buf=()=>{const v=document.createElement('canvas');v.width=1920;v.height=1080;return v};
const CH=buf(),RIM=buf();
window.load=async p=>{P0=p;SKY=layer(()=>{sky();land();
    const G=g.createRadialGradient(60,120,10,60,120,900);G.addColorStop(0,'rgba(255,250,215,.95)');G.addColorStop(.12,'rgba(255,225,140,.55)');G.addColorStop(1,'rgba(255,190,90,0)');g.globalCompositeOperation='screen';g.fillStyle=G;g.fillRect(0,0,1920,1080);g.globalCompositeOperation='source-over'});
  ARK=lit(layer(()=>ark()));ARKSEA=lit(layer(()=>{g.translate(0,30);ark(true)}))};
function shadow(x,y,rx){g.save();g.translate(x,y);g.scale(1,.18);const G=g.createRadialGradient(0,0,0,0,0,rx);G.addColorStop(0,'rgba(45,18,10,.6)');G.addColorStop(1,'rgba(45,18,10,0)');g.fillStyle=G;g.beginPath();g.arc(0,0,rx,0,7);g.fill();g.restore()}
function rays(){g.save();g.globalCompositeOperation='screen';for(let i=0;i<6;i++){const a=.18+i*.17+.025*Math.sin(T*.8+i*2),w=.035+.02*rnd(i);const G=g.createRadialGradient(40,80,100,40,80,1700);G.addColorStop(0,`rgba(255,230,150,${.11+.04*Math.sin(T*1.7+i)})`);G.addColorStop(1,'rgba(255,230,150,0)');
    g.beginPath();g.moveTo(40,80);g.arc(40,80,1800,a-w,a+w);g.fillStyle=G;g.fill()}g.restore()}
function grade(){g.save();g.globalCompositeOperation='soft-light';let G=g.createLinearGradient(0,0,1920,400);G.addColorStop(0,'rgba(255,180,60,.55)');G.addColorStop(.55,'rgba(255,200,120,.2)');G.addColorStop(1,'rgba(40,70,190,.7)');g.fillStyle=G;g.fillRect(0,0,1920,1080);
  g.globalCompositeOperation='source-over';G=g.createRadialGradient(800,500,520,960,540,1250);G.addColorStop(0,'rgba(20,8,35,0)');G.addColorStop(1,'rgba(20,8,35,.48)');g.fillStyle=G;g.fillRect(0,0,1920,1080);
  if(T%2.6<.12){g.globalCompositeOperation='screen';G=g.createRadialGradient(1700,0,0,1700,0,1300);G.addColorStop(0,`rgba(180,210,255,${.7*(1-(T%2.6)/.12)})`);G.addColorStop(1,'rgba(180,210,255,0)');g.fillStyle=G;g.fillRect(0,0,1920,1080)}g.restore()}
function art(m){g.drawImage(SKY,0,0);
  for(let i=0;i<110;i++){const x=1150+rnd(i)*800-(T*120)%80,y=(rnd(i+300)*520+T*700)%520;stroke(`M${x} ${y}l-14 42`,2.5,'rgba(215,232,255,.45)')}
  g.drawImage(ARK,0,0);const bob=(k,a=6)=>a*Math.abs(Math.sin(T*(WALK?9:2.5)+k)),adv=WALK?(T*30)%90:0;
  for(const[x,y,r]of[[115,960,130],[215,990,130],[1600,930,100],[1730,975,100],[960,975,200],[830,1000,210],[1200,1030,140],[1345,1038,150],[115,1002,160],[285,1018,160]])shadow(x+adv*.7,y,r);
  shadow(640,1026,300);
  const cq=CH.getContext('2d');cq.clearRect(0,0,1920,1080);const main=g;g=cq;
  giraffe(75+adv,760+bob(1),.95);giraffe(215+adv,800+bob(2),.85);deer(1600+adv*.4,825+bob(5),.8);deer(1730+adv*.4,860+bob(6),.85);
  elephant(960+adv,845+bob(3,4),1.02);elephant(830+adv,865+bob(4,4),1.12);zebra(1200+adv,900+bob(7),1.05);zebra(1345+adv,905+bob(8),1.15);lion(115+adv,935+bob(9),1.05);lion(285+adv,950+bob(10),.95);
  g.save();g.translate(0,4*Math.sin(T*3));noah(POSE);g.restore();
  g=main;g.drawImage(CH,0,0);
  const r=RIM.getContext('2d');r.globalCompositeOperation='source-over';r.clearRect(0,0,1920,1080);r.drawImage(CH,0,0);r.globalCompositeOperation='source-in';r.fillStyle='#ffd98a';r.fillRect(0,0,1920,1080);r.globalCompositeOperation='destination-out';r.drawImage(CH,9,7);
  g.save();g.globalCompositeOperation='screen';g.globalAlpha=.55;g.drawImage(RIM,0,0);g.restore();
  sign();
  plant(30,1080,1.3);plant(120,1100,.9);rays();grade()}
function cam(cx,cy,z,m='A',rot=0){if(g.filter!=='none'){const b=layer(()=>cam(cx,cy,z,m,rot));g.drawImage(b,0,0);return}const s=z*(1+Math.abs(rot)*.7),hw=W/2/z,hh=H/2/z;cx=Math.max(hw,Math.min(W-hw,cx*1.148));cy=Math.max(hh,Math.min(H-hh,cy*1.148));
  g.save();g.translate(W/2,H/2);g.rotate(rot);g.scale(s,s);g.translate(-cx,-cy);art(m);g.restore()}
function txt(s,x,y,size,col,k,rot=0){if(k<=0)return;g.save();g.translate(x,y);g.rotate(rot);g.scale(k,k);g.globalAlpha=cl(2.2-k*.6);g.font=`italic 900 ${size}px "DejaVu Sans"`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
  const w=g.measureText(s).width;if(w>1780)g.scale(1780/w,1780/w);g.lineWidth=size*.26;g.strokeStyle='#0b0612';g.strokeText(s,10,12);g.strokeText(s,0,0);g.fillStyle=col;g.fillText(s,0,0);g.restore()}
function band(y,h,col,k,rot=-.05){if(k<=0)return;g.save();g.translate(960,y);g.rotate(rot);g.fillStyle=col;const w=2200*out(k);g.fillRect(-1100,-h/2,w,h);g.fillStyle='rgba(255,255,255,.5)';g.fillRect(-1100+w-40,-h/2,40,h);g.restore()}
function speed(k,col='255,255,255'){for(let i=0;i<70;i++){const a=rnd(i)*6.283,r=560+rnd(i+1)*260-200*rnd(i+Math.floor(k*30)),w=.008+.012*rnd(i+2);g.beginPath();g.moveTo(960+Math.cos(a)*r*1.25,540+Math.sin(a)*r*.8);g.lineTo(960+Math.cos(a-w)*1500,540+Math.sin(a-w)*1500);g.lineTo(960+Math.cos(a+w)*1500,540+Math.sin(a+w)*1500);g.fillStyle=`rgba(${col},${.55*rnd(i+4)})`;g.fill()}}
function rain(t,a){g.strokeStyle=`rgba(200,225,255,${a})`;g.lineWidth=3;for(let i=0;i<320;i++){const x=(rnd(i)*2300-t*520)%2300,y=(rnd(i+400)*1300+t*(1500+600*rnd(i+7)))%1300-120;g.beginPath();g.moveTo((x+2300)%2300-180,y);g.lineTo((x+2300)%2300-200,y+48);g.stroke()}}
function bolt(seed,x){g.save();g.shadowColor='#bfe0ff';g.shadowBlur=40;g.beginPath();let y=0;g.moveTo(x,0);for(let i=0;i<8;i++){x+=(rnd(seed+i)-.5)*130;y+=70;g.lineTo(x,y)}g.lineWidth=9;g.strokeStyle='#fff';g.stroke();g.restore()}
function boat(x,y,s,r){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);g.drawImage(ARKSEA,-1310,-680);
  g.globalCompositeOperation='screen';for(let k=0;k<4;k++){const x=60+k*92+21,y=-511,G=g.createRadialGradient(x,y,0,x,y,70);G.addColorStop(0,'rgba(255,200,80,.95)');G.addColorStop(1,'rgba(255,150,40,0)');g.fillStyle=G;g.fillRect(x-70,y-70,140,140)}g.restore()}
function sea(t,level,col,amp,off){g.beginPath();g.moveTo(-50,1130);for(let x=-50;x<=1970;x+=25)g.lineTo(x,level+amp*Math.sin(x/170+t*2.6+off)+amp*.4*Math.sin(x/70-t*4+off));g.lineTo(1970,1130);g.fillStyle=col;g.fill();g.lineWidth=7;g.strokeStyle='rgba(220,245,255,.6)';g.stroke()}
function storm(t,u){const G=g.createLinearGradient(0,0,0,800);G.addColorStop(0,'#0a1030');G.addColorStop(1,'#3d5b8c');g.fillStyle=G;g.fillRect(-60,-60,2040,1200);
  for(let i=0;i<22;i++){const x=(i*190+t*60*(1+i%3*.4))%2400-240,y=60+90*rnd(i);for(let k=0;k<4;k++){g.beginPath();g.ellipse(x+k*70,y+30*rnd(i*4+k),110,70,0,0,7);g.fillStyle=i%2?'#1c2647':'#2a3660';g.fill()}}
  const f=(u%1.5);if(f<.16){bolt(Math.floor(u/1.5)*13+3,300+1300*rnd(Math.floor(u/1.5)));g.fillStyle=`rgba(200,225,255,${.45*(1-f/.16)})`;g.fillRect(0,0,W,H)}}
function dove(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);g.lineJoin='round';g.strokeStyle='#111';g.lineWidth=7;const fl=Math.sin(t*14);
  const shape=(f)=>{g.fillStyle=f;g.fill();g.stroke()};g.beginPath();g.moveTo(-60,0);g.quadraticCurveTo(-70,-90*fl-40,40,-110*fl-30);g.quadraticCurveTo(20,-30,30,0);shape('#e4ecf7');
  g.beginPath();g.ellipse(0,10,95,48,-.1,0,7);shape('#fff');g.beginPath();g.arc(82,-22,40,0,7);shape('#fff');g.beginPath();g.moveTo(-85,5);g.lineTo(-165,-25);g.lineTo(-150,45);g.closePath();shape('#fff');
  g.beginPath();g.moveTo(118,-25);g.lineTo(150,-12);g.lineTo(116,-6);g.closePath();shape('#ffb02e');g.beginPath();g.arc(92,-30,7,0,7);g.fillStyle='#111';g.fill();
  g.beginPath();g.moveTo(140,-10);g.lineTo(195,45);g.lineWidth=7;g.strokeStyle='#4b6b1f';g.stroke();for(let i=0;i<5;i++){g.beginPath();g.ellipse(152+i*11,6+i*10+(i%2?-12:12),20,9,i%2?-.3:1.1,0,7);g.fillStyle='#5cae2f';g.fill();g.lineWidth=3;g.strokeStyle='#22400d';g.stroke()}g.restore()}
const GEST={rest:[[800,640,'fist'],[362,503,'grip']],explain:[[885,555,'open'],[362,503,'grip']],point:[[985,415,'point'],[362,503,'grip']],sky:[[905,215,'point'],[362,503,'grip']],
  chest:[[690,590,'open'],[362,503,'grip']],open:[[975,515,'open'],[300,585,'open']],fist:[[880,420,'fist'],[362,503,'grip']],no:[[905,420,'open'],[362,503,'grip']],show:[[960,490,'open'],[362,503,'grip']],
  three:[[890,370,'three'],[362,503,'grip']],two:[[890,370,'two'],[362,503,'grip']],wave:[[935,300,'open'],[362,503,'grip']],both:[[945,265,'open'],[330,260,'open']]};
function acting(t,P){const C=P.cues;let k=0;while(k+1<C.length&&t>=C[k+1][0])k++;const cur=t>=C[0][0]?C[k][1]:'rest',prev=k?C[k-1][1]:'rest',x=cl((t-C[k][0])/.32),e=x>=1?1:1+2.7*(x-1)**3+1.7*(x-1)**2;
  let w=-9;for(const q of P.words){if(q[1]<=t)w=q[1];else break}const beat=Math.max(0,1-(t-w)/.22),talking=P.words.some(q=>t>=q[1]-.05&&t<q[2]+.12);
  const mix=(i)=>{const a=GEST[prev][i],b=GEST[cur][i];return[lp(a[0],b[0],e),lp(a[1],b[1],e)-(i===0?16*beat:0),x>.35?b[2]:a[2]]};
  const R=mix(0),L=mix(1);if(cur==='wave')R[0]+=38*Math.sin(t*16);if(cur==='no')R[0]+=45*Math.sin(t*15);
  const[m,o]=P.mouth[Math.round(t*30)]||['M',0];
  return{R,L,m,o,talk:talking,brow:(cur==='sky'||cur==='both'?14:0)+9*beat,nod:9*beat,tilt:.035*Math.sin(t*2.3)+(cur==='chest'?-.07:cur==='sky'?-.05:cur==='point'?.04:0)}}
function pip(x,y,r,k){if(k<=0)return;g.save();g.translate(x,y);g.scale(k,k);g.beginPath();g.arc(0,0,r,0,7);const G=g.createLinearGradient(0,-r,0,r);G.addColorStop(0,'#2f86e6');G.addColorStop(1,'#f2a843');g.fillStyle=G;g.fill();
  g.save();g.clip();g.scale(r/235,r/235);g.translate(-665,-375);noah({...POSE,pose:''});g.restore();g.beginPath();g.arc(0,0,r,0,7);g.lineWidth=18;g.strokeStyle='#0b0612';g.stroke();g.lineWidth=9;g.strokeStyle='#ffd814';g.stroke();g.restore()}
window.draw=t=>{const P=P0,{S,END,words,anim}=P;let i=0;for(let k=1;k<S.length;k++)if(t>=S[k]-.1)i=k;const K=P.K[i],LI=n=>P.K.indexOf(n);
  let u=t-(i?S[i]-.1:0),ai=-1;if(K==='animales'){anim.forEach((a,k)=>{if(t>=a[1]-.1)ai=k});if(ai>=0)u=t-anim[ai][1]+.1;else ai=0}
  const hit=cl(1-u/.28),sh=28*hit*hit,m='M';
  T=t;WALK=K==='animales'||K==='suban'?1:0;POSE=acting(t,P);
  if(K==='obedece'){const hf=((u-.15+.45)%.45)/.45;if(u<2.4)Object.assign(POSE,{pose:'hammer',swing:hf<.55?hf/.55*.15:hf<.7?.15+(hf-.55)/.15*.85:1-(hf-.7)/.3})}
  const bt=(t*128/60)%1,beat=Math.pow(1-bt,6);
  g.fillStyle='#000';g.fillRect(0,0,W,H);g.save();g.translate(sh*Math.sin(t*97),sh*Math.cos(t*83));g.translate(960,540);g.scale(1+.022*beat,1+.022*beat);g.translate(-960,-540);
  const punch=1+.3*hit*hit;
  if(K==='hook'){const k=sm((t-1.6)/.2);cam(lp(640,600,k),380,lp(1.4,1.55,k)*punch+.02*u,'A',.04*hit);if(t<1.75){g.fillStyle='rgba(8,12,45,.25)';g.fillRect(-50,-50,2020,1180);rain(t,.5);if(t%0.8<.12)bolt(7+Math.floor(t/.8),1450)}}
  if(K==='orden'){cam(lp(700,820,sm(u/2.6)),390,(1.4+.03*u)*punch,'A',-.03*hit)}
  if(K==='suban'){cam(730,430,(1.45+.09*u)*punch,m,.015*Math.sin(t*3))}
  if(K==='animales'){const V=[[174,810,2.1],[150,610,1.9],[830,750,1.9],[1170,755,2.05],[1450,750,2.3]][ai],dir=ai%2?1:-1,slide=(1-out(u/.22))*dir*900;g.save();g.translate(slide,0);cam(V[0]+dir*u*25,V[1],(V[2]+.12*u)*punch,'A');g.restore();
    if(u<.18){g.globalAlpha=.35;g.save();g.translate(slide+dir*130,0);cam(V[0],V[1],V[2]*punch,'A');g.restore();g.globalAlpha=1}}
  if(K==='lluvia'||K==='flota'){storm(t,t-S[LI('lluvia')]+.1);const rise=K==='lluvia'?lp(1000,780,sm(u/3.5)):lp(780,640,sm(u/1.5));sea(t,rise-90,'#2b5f9e',30,2);const z=K==='lluvia'?1+.04*u:1.15-.03*u;boat(960,rise-40+26*Math.sin(t*2.2),(K==='lluvia'?.9:1.02)*z*punch,.06*Math.sin(t*1.7));sea(t,rise+50,'#1f4b85',34,0);sea(t,rise+170,'#14336a',40,4);rain(t,.65);
    g.save();g.globalCompositeOperation='screen';let L=g.createRadialGradient(960,rise-60,40,960,rise-60,700);L.addColorStop(0,'rgba(120,170,255,.28)');L.addColorStop(1,'rgba(120,170,255,0)');g.fillStyle=L;g.fillRect(0,0,W,H);g.restore();
    L=g.createRadialGradient(960,540,450,960,540,1200);L.addColorStop(0,'rgba(0,0,20,0)');L.addColorStop(1,'rgba(0,0,20,.6)');g.fillStyle=L;g.fillRect(0,0,W,H)}
  if(K==='paloma'){const k=sm(u/.3);cam(lp(760,900,sm(u/3)),330,(1.3+.04*u)*punch,m);const f=sm(u/2.6);dove(lp(2100,1420,f),lp(120,330,f)+40*Math.sin(t*5),1.25,t)}
  if(K==='promesa'){const k=out(u/1.2);cam(836,470,lp(1.5,1,k)+.008*u,'A');if(u>1){const s=(t*.6)%1;for(let j=0;j<14;j++){const q=(rnd(j)+t*.4)%1;g.fillStyle=`rgba(255,240,150,${Math.sin(q*3.14)})`;g.font='900 46px "DejaVu Sans"';g.fillText('✦',rnd(j+3)*1800+50,900-q*700)}}}
  g.restore();
  // motion graphics
  const at=(a,b)=>t>=a&&t<b;
  if(K==='hook'){const w=words.filter(x=>x[3]===0),T=(n)=>w[Math.min(n,w.length-1)][1];if(at(0,1.75)){band(100,160,'#e11d2e',(t-.1)/.25);txt('EL CIELO',960,100,130,'#fff',slam(t-.15),-.05);band(945,170,'#ffd814',(t-T(3))/.2,.03);txt('SE IBA A ROMPER',960,945,120,'#fff',slam(t-T(3)),.03)}
    else{txt('Y YO TENÍA',1430,130,100,'#fff',slam(t-T(6)),.03);txt('QUE ESTAR LISTO',1350,940,120,'#ffd814',slam(t-T(10)),-.05)}}
  if(K==='orden'){const q=words.find(x=>x[3]===i&&x[0].startsWith('CONSTR'));if(q){band(850,230,'rgba(225,29,46,.95)',(t-q[1]+.1)/.2);txt('¡CONSTRUYE',960,795,110,'#fff',slam(t-q[1]),-.05);txt('UN ARCA!',960,905,150,'#ffd814',slam(t-q[1]-.4),-.05)}txt('GÉNESIS 6',250,90,58,'#fff',slam(u-.2))}
  if(K==='suban'){const q=words.find(x=>x[3]===i&&x[0]==='DE');if(q&&t>=q[1]){speed(t,'255,216,20');txt('¡DE DOS',1500,760,150,'#ffd814',slam(t-q[1]),-.1);txt('EN DOS!',1500,920,150,'#fff',slam(t-q[1]-.3),-.1)}}
  if(K==='animales'){band(900,200,['#e11d2e','#7c3aed','#2563eb','#111','#ea580c'][ai],u/.18,-.04);txt(anim[ai][0].toUpperCase()+'!',800,900,150,'#fff',slam(u-.05),-.04);g.save();g.translate(1600,880);g.scale(slam(u-.12),slam(u-.12));g.rotate(u*.8);g.beginPath();for(let j=0;j<24;j++){const a=j*.2618,r=j%2?120:165;g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath();g.fillStyle='#ffd814';g.fill();g.lineWidth=10;g.strokeStyle='#111';g.stroke();g.restore();txt('x2',1600,880,120,'#111'==''?'':'#fff',slam(u-.12))}
  if(K==='lluvia'){const n=Math.round(lp(1,40,cl((u-.5)/2.6)));txt('DÍA',330,120,90,'#fff',slam(u-.3));txt(String(n),330,370,250,'#ffd814',slam(u-.3)*(n<40?1+.04*Math.sin(t*40):1.15));if(n===40)txt('¡Y 40 NOCHES!',1400,190,100,'#fff',slam(u-3.1),.05)}
  if(K==='flota'){const q=words.find(x=>x[3]===i&&x[0]==='PERO');if(q&&t>=q[1]){band(170,210,'#ffd814',(t-q[1])/.18,-.03);txt('¡EL ARCA FLOTÓ!',960,170,140,'#111'===''?'':'#fff',slam(t-q[1]),-.03)}}
  if(K==='paloma'&&u>1.6){txt('¡UNA RAMA',1480,800,120,'#fff',slam(u-1.6),.05);txt('DE OLIVO!',1480,940,140,'#7ee04a',slam(u-1.9),.05)}
  if(K==='promesa'){const q=words.find(x=>x[3]===i&&x[0]==='ÉL');if(q&&t>=q[1]){band(930,210,'rgba(11,6,18,.88)',(t-q[1])/.25,0);txt('DIOS CUMPLE SUS PROMESAS',960,930,100,'#ffd814',slam(t-q[1]),0)}txt('GÉNESIS 9',1640,80,58,'#fff',slam(u-1))}
  // --- escenas nuevas ---
  const q0=n=>{const q=words.find(x=>x[3]===i&&x[0].startsWith(n));return q?q[1]:1e9};
  if(K==='mal'){g.filter='saturate(.25) brightness(.55)';cam(lp(520,700,sm(u/5)),430,1.55+.03*u,'M');g.filter='none';g.fillStyle='rgba(150,10,30,.28)';g.fillRect(0,0,W,H);
    const k=sm((t-q0('PERO'))/.5);if(k>0){const G=g.createRadialGradient(960,480,80,960,480,900);G.addColorStop(0,`rgba(255,215,90,${.55*k})`);G.addColorStop(1,'rgba(255,215,90,0)');g.fillStyle=G;g.fillRect(0,0,W,H);g.globalAlpha=k;cam(700,400,1.75+.02*u,'M');g.globalAlpha=1}
    if(t<q0('PERO')){band(230,190,'#111',u/.2,-.05);txt('¡VIOLENCIA!',960,230,160,'#e11d2e',slam(t-q0('VIOLENCIA')),-.05)}else{band(880,200,'#ffd814',(t-q0('PERO'))/.2,.03);txt('YO CAMINABA CON DIOS',960,880,100,'#fff',slam(t-q0('YO')),.03)}}
  if(K==='madera'){g.fillStyle='#0d3b78';g.fillRect(-60,-60,2040,1200);g.strokeStyle='rgba(255,255,255,.16)';g.lineWidth=2;for(let x=(t*60)%80-80;x<2000;x+=80){g.beginPath();g.moveTo(x,0);g.lineTo(x,1080);g.stroke()}for(let y=0;y<1080;y+=80){g.beginPath();g.moveTo(0,y);g.lineTo(1920,y);g.stroke()}
    boat(930,600,.85*slam(u-.05)*punch,0);
    const tag=(s,x,y,tx,ty,t0)=>{const k=out((t-t0)/.25);if(k<=0)return;g.beginPath();g.moveTo(x,y);g.lineTo(lp(x,tx,k),lp(y,ty,k));g.lineWidth=8;g.strokeStyle='#ffd814';g.stroke();g.beginPath();g.arc(x,y,18,0,7);g.fillStyle='#ffd814';g.fill();txt(s,tx,ty,76,'#fff',slam(t-t0-.1))};
    tag('MADERA DE GOFER',666,642,520,930,q0('MADERA'));tag('3 PISOS',1340,480,1650,300,q0('TRES'));tag('1 PUERTA',1210,540,380,200,q0('PUERTA'));txt('PLANOS DEL ARCA',1330,90,74,'#ffd814',slam(u-.2));txt('GÉNESIS 6',1640,990,54,'#fff',slam(u-.4))}
  if(K==='obedece'){const hits=Math.floor((u-.15)/.45),hf=(u-.15)%.45,kk=u>.15&&hits<5?cl(1-hf/.18):0;g.save();g.translate(0,30*kk);cam(lp(700,820,sm(u/4)),lp(450,400,sm(u/4)),1.5+.05*kk,'A',.015*kk*(hits%2?1:-1));g.restore();
    if(u>.15&&hits<5){const x=[500,1350,800,1500,600][hits],y=[300,380,600,650,500][hits];txt('¡PUM!',x,y,120,'#ffd814',slam(hf),hits%2?.2:-.2)}
    band(900,200,'#e11d2e',(t-q0('EXACTAMENTE'))/.2,-.03);txt('¡OBEDECÍ EN TODO!',960,900,140,'#fff',slam(t-q0('EXACTAMENTE')),-.03)}
  if(K==='ararat'){const G=g.createLinearGradient(0,0,0,900);G.addColorStop(0,'#38a3ff');G.addColorStop(1,'#ffe0a8');g.fillStyle=G;g.fillRect(-60,-60,2040,1200);
    g.save();g.translate(960,700);const z=1+.035*u;g.scale(z,z);g.translate(-960,-700);
    for(let j=0;j<60;j++){const a=j*.105+t*.05;if(j%2){g.beginPath();g.moveTo(1500,260);g.arc(1500,260,1600,a,a+.07);g.fillStyle='rgba(255,255,255,.08)';g.fill()}}
    const mt=(p,c)=>{g.beginPath();p.forEach((v,j)=>j?g.lineTo(...v):g.moveTo(...v));g.closePath();g.fillStyle=c;g.fill();g.save();g.clip();const xs=p.map(v=>v[0]),a=Math.min(...xs),b=Math.max(...xs),S2=g.createLinearGradient(a,1000,b,600);S2.addColorStop(0,'rgba(30,10,60,.45)');S2.addColorStop(.5,'rgba(30,10,60,0)');S2.addColorStop(1,'rgba(255,225,130,.55)');g.fillStyle=S2;g.fillRect(a,0,b-a,1200);g.restore();g.lineWidth=8;g.strokeStyle='#2b1a3a';g.stroke()};
    mt([[-100,1100],[260,560],[620,1100]],'#7b6bb5');mt([[1300,1100],[1700,520],[2100,1100]],'#7b6bb5');mt([[180,1100],[760,640],[1180,640],[1750,1100]],'#8a5a38');mt([[480,862],[760,640],[1180,640],[1450,858],[1250,800],[1050,860],[850,795],[650,870]],'#6fbf4a');
    boat(965,lp(330,520,out(u/1.2)),.65,lp(.12,0,out(u/1.2)));sea(t,lp(880,1010,sm(u/4)),'#2f7fc4',20,1);
    g.globalCompositeOperation='screen';const A=g.createRadialGradient(1500,260,0,1500,260,900);A.addColorStop(0,'rgba(255,245,190,.9)');A.addColorStop(.15,'rgba(255,200,110,.45)');A.addColorStop(1,'rgba(255,170,90,0)');g.fillStyle=A;g.fillRect(-60,-60,2040,1200);g.restore();
    band(150,180,'#111',(t-q0('ARARAT'))/.2,.02);txt('MONTES DE ARARAT',960,150,120,'#ffd814',slam(t-q0('ARARAT')),.02);txt('GÉNESIS 8',220,330,54,'#fff',slam(u-.6))}
  if(K==='pregunta'){g.filter=`brightness(${lp(1,.55,sm(u/1))})`;cam(960,440,1.35+.012*u,'M');g.filter='none';txt('¿CONFIARÍAS',1390,300,120,'#fff',slam(t-q0('CONFIARÍAS')),-.03);txt('EN DIOS',1390,450,130,'#fff',slam(t-q0('DIOS')),-.03);txt('CON EL CIELO',1390,620,100,'#ffd814',slam(t-q0('AUNQUE')),-.03);txt('DESPEJADO?',1390,740,110,'#ffd814',slam(t-q0('DESPEJADO')),-.03);
    if(t>words[words.length-1][2]){band(850,170,'#e11d2e',(t-words[words.length-1][2])/.2,.02);txt('COMENTA “AMÉN” 👇',960,850,90,'#fff',slam(t-words[words.length-1][2]),.02)}}
  // subtitulos: grupos de palabras, la actual en amarillo
  const line=words.filter(x=>x[3]===i);let j=-1;line.forEach((x,k)=>{if(t>=x[1])j=k});
  if(j>=0&&K!=='animales'&&K!=='hook'&&K!=='pregunta'&&K!=='mal'&&t<line[line.length-1][2]+.3){const a=Math.floor(j/3)*3,gr=line.slice(a,a+3);g.save();g.font='900 62px "DejaVu Sans"';g.textBaseline='middle';const ws=gr.map(x=>g.measureText(x[0]).width),tw=ws.reduce((p,q)=>p+q,0)+26*(gr.length-1);
    let x=960-tw/2;const y=K==='orden'?80:K==='promesa'&&j>=5?80:1010;g.lineJoin='round';gr.forEach((q,k)=>{const on=a+k===j;g.lineWidth=18;g.strokeStyle='#0b0612';g.strokeText(q[0],x,y-(on?8:0));g.fillStyle=on?'#ffd814':'#fff';g.fillText(q[0],x,y-(on?8:0));x+=ws[k]+26});g.restore()}
  const PIP={madera:[1665,810],animales:[1660,270],lluvia:[1660,800],flota:[1660,800],ararat:[260,780]}[K];
  if(PIP)pip(PIP[0],PIP[1],215,slam(u-.05));
  // --- capa agresiva ---
  if(u<.22){const k=1-u/.22;for(let j=0;j<14;j++){const y=rnd(j+Math.floor(t*30))*1040,h=12+60*rnd(j+5),dx=(rnd(j+9+Math.floor(t*30))-.5)*260*k;g.drawImage(c,0,y,W,h,dx,y,W,h)}
    g.save();g.globalCompositeOperation='screen';g.globalAlpha=.3*k;g.drawImage(c,28*k,0);g.drawImage(c,-28*k,0);g.restore()}
  if(u<.45&&K!=='pregunta')speed(t,['255,255,255','255,216,20','225,29,46'][i%3]);
  if(u<.6){const k=out(u/.6);for(let j=0;j<14;j++){const a=j*.449+i,r=250+900*k;g.save();g.translate(960+Math.cos(a)*r*1.3,540+Math.sin(a)*r*.8);g.rotate(a+u*9);g.globalAlpha=1-k;g.fillStyle=['#ffd814','#e11d2e','#fff','#22d3ee'][j%4];
      if(j%2)g.fillRect(-34,-9,68,18);else{g.beginPath();g.moveTo(0,-30);g.lineTo(27,18);g.lineTo(-27,18);g.fill()}g.restore()}}
  g.save();g.globalAlpha=.35+.65*beat;g.strokeStyle='#ffd814';g.lineWidth=12;for(const[x,y,a,b]of[[36,36,1,1],[1884,36,-1,1],[36,1044,1,-1],[1884,1044,-1,-1]]){g.beginPath();g.moveTo(x+a*90,y);g.lineTo(x,y);g.lineTo(x,y+b*90);g.stroke()}g.restore();
  // barras de transicion y destello
  if(i>0&&K!=='animales'&&u<.3){for(let k=0;k<5;k++){const x=lp(-400,2300,out(u/.3))+k*90-200;g.save();g.translate(x,540);g.rotate(.35);g.fillStyle=['#e11d2e','#ffd814','#fff','#7c3aed','#111'][k];g.globalAlpha=1-u/.3;g.fillRect(-35,-900,70,1800);g.restore()}}
  if(u<.1&&t>.3){g.fillStyle=`rgba(255,255,255,${1-u/.1})`;g.fillRect(0,0,W,H)}
  if(t>END-.35){g.fillStyle=`rgba(0,0,0,${cl((t-END+.35)/.35)})`;g.fillRect(0,0,W,H)}
};
