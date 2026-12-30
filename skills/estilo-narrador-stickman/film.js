const c=document.getElementById('c'),g=c.getContext('2d'),W=1080,H=1920;
const cl=x=>Math.max(0,Math.min(1,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},lp=(a,b,k)=>a+(b-a)*k;
const pop=x=>{x=cl(x/.2);return x?1+2*(x-1)**3+1*(x-1)**2:0};
const rnd=i=>{const s=Math.sin(i*91.7+13.1)*43758.5453;return s-Math.floor(s)};
function ell(x,y,rx,ry,f,a=0){g.beginPath();g.ellipse(x,y,rx,ry,a,0,7);g.fillStyle=f;g.fill()}
function shape(pts,f,lw=7){g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath();g.fillStyle=f;g.fill();if(lw){g.lineWidth=lw;g.strokeStyle='#3a2a20';g.lineJoin='round';g.stroke()}}
function line(pts,w,col){g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.lineWidth=w;g.strokeStyle=col;g.lineCap='round';g.lineJoin='round';g.stroke()}
function blob(x,y,rx,ry,f){ell(x,y,rx+6,ry+6,'#3a2a20');ell(x,y,rx,ry,f)}
function hills(sky,h1,h2,ground){const G=g.createLinearGradient(0,0,0,1300);G.addColorStop(0,sky);G.addColorStop(1,'#fbf3e2');g.fillStyle=G;g.fillRect(-100,-100,W+200,H+200);
  for(let i=0;i<3;i++){const x=200+i*340,y=330+(i%2)*120;for(const[dx,dy,r]of[[0,0,50],[55,-22,64],[120,0,48]])ell(x+dx,y+dy,r,r*.65,'#fff')}
  for(const[y,c,a]of[[1080,h1,0],[1230,h2,2.4]]){g.beginPath();g.moveTo(-100,H);for(let x=-100;x<=1180;x+=30)g.lineTo(x,y+75*Math.sin(x/220+a));g.lineTo(1180,H);g.fillStyle=c;g.fill()}
  g.fillStyle=ground;g.fillRect(-100,1430,W+200,600);line([[-100,1430],[1180,1430]],6,'#b9986a');for(let i=0;i<30;i++)ell(rnd(i)*W,1470+rnd(i+9)*430,8+12*rnd(i+3),5+6*rnd(i+5),'#d2b27f')}
function tent(x,y,c){shape([[x-110,y],[x,y-170],[x+110,y]],c);shape([[x-28,y],[x,y-80],[x+28,y]],'#5b4436',0)}
function soldier(x,y,c,t){line([[x-18,y-90],[x-26,y]],13,'#3a2a20');line([[x+18,y-90],[x+26,y]],13,'#3a2a20');shape([[x-42,y-200],[x+42,y-200],[x+62,y-80],[x-62,y-80]],c);blob(x,y-262,55,55,'#fff6ea');g.beginPath();g.arc(x,y-280,60,3.14,6.28);g.fillStyle='#c9a15a';g.fill();g.stroke();
  for(const d of[-1,1]){ell(x+d*19,y-255,10,13,'#3a2a20');line([[x+d*32,y-283],[x+d*8,y-295]],6,'#3a2a20')}ell(x+3*Math.sin(t*25),y-228,12,9,'#3a2a20')}
function giant(x,y,s,fall){g.save();g.translate(x,y);g.scale(s,s);g.rotate(1.5708*fall);
  line([[-60,-300],[-80,-10]],44,'#3a2a20');line([[60,-300],[80,-10]],44,'#3a2a20');shape([[-120,-620],[120,-620],[165,-260],[-165,-260]],'#d98274');shape([[-125,-430],[125,-430],[130,-385],[-130,-385]],'#e6c46a');
  line([[-110,-590],[-210,-440],[-200,-330]],38,'#c56d60');line([[110,-590],[215,-500],[230,-390]],38,'#c56d60');line([[235,-900],[235,0]],20,'#a9794a');shape([[205,-900],[235,-1010],[265,-900]],'#cfd6dd');
  blob(0,-750,135,135,'#fff1e4');shape([[-115,-725],[-80,-560],[0,-530],[80,-560],[115,-725],[0,-660]],'#6b4a36');g.beginPath();g.arc(0,-800,145,3.14,6.28);g.fillStyle='#d9ad55';g.fill();g.stroke();shape([[-40,-940],[10,-1020],[80,-935]],'#c95a50');
  for(const d of[-1,1]){if(fall>.1){line([[d*50-18,-768],[d*50+18,-732]],11,'#3a2a20');line([[d*50+18,-768],[d*50-18,-732]],11,'#3a2a20')}else{ell(d*50,-750,14,19,'#3a2a20');line([[d*92,-808],[d*18,-778]],14,'#3a2a20')}}
  blob(-220,-390,82,100,'#d9ad55');ell(-220,-390,25,30,'#c95a50');g.restore()}
function sheep(x,y,s){g.save();g.translate(x,y);g.scale(s,s);line([[-30,0],[-30,45]],12,'#3a2a20');line([[35,0],[35,45]],12,'#3a2a20');for(const[dx,dy,r]of[[0,-25,70],[-55,-15,45],[50,-20,48],[-10,-55,48]])blob(dx,dy,r,r*.8,'#fffdf7');for(const[dx,dy,r]of[[0,-25,66],[-45,-18,40],[40,-22,42]])ell(dx,dy,r,r*.75,'#fffdf7');blob(88,-50,34,40,'#6d584a');ell(96,-58,6,8,'#fff');g.restore()}
function scene(i,t){const u=t-P.S[i];
  if(i===0){hills('#a9d4f0','#cbb8de','#b5d39a','#ead3a4');tent(150,1330,'#e59a8c');tent(930,1300,'#e9c76f');giant(840,1440,.72,0)}
  if(i===1){hills('#f3c9a5','#c9a9c9','#c6c98c','#e5c795');giant(760,1470,1.08,0);soldier(120,1480,'#8fb3dd',t);soldier(245,1545,'#b59ad6',t+1);soldier(975,1560,'#8cc7a8',t+2)}
  if(i===2){hills('#b8e0ef','#b8d3a0','#9fc786','#d9d09a');for(const[x,y,c]of[[90,1180,'#7faa6a'],[1000,1120,'#8cb873']]){line([[x,y],[x,y+260]],34,'#8a6a4a');blob(x,y,110,130,c)}
    g.beginPath();g.ellipse(640,1650,620,115,0,0,7);g.fillStyle='#8fd0e6';g.fill();for(let k=0;k<8;k++)line([[180+k*120+18*Math.sin(t*2+k),1620+(k%3)*30],[235+k*120+18*Math.sin(t*2+k),1620+(k%3)*30]],7,'#fff');
    sheep(150,1390,1);sheep(930,1370,.85);for(let k=0;k<5;k++){const q=pop(u-2-k*.22);if(q)blob(680+k*88,1650+(k%2)*34,36*q,27*q,'#b9bfc9')}}
  if(i===3){hills('#a9d4f0','#cbb8de','#b5d39a','#ead3a4');const q=t-P.cay,f=sm(q/.6);giant(lp(850,1040,f),1440,lp(.78,.55,f),-f);
    if(q>-.5&&q<0){const k=(q+.5)/.5,x=lp(330,850,k),y=lp(1150,860,k);for(let n=1;n<4;n++)line([[x-n*60,y+n*26],[x-n*60-40,y+n*26+18]],9,'#fff');blob(x,y,34,27,'#b9bfc9')}
    if(q>0&&q<.5){const s=[];for(let n=0;n<18;n++){const a=n*.349,r=n%2?55:135;s.push([850+Math.cos(a)*r*pop(q),860+Math.sin(a)*r*pop(q)])}shape(s,'#ffd84a')}}}
// narrador: gorra hacia atras, lentes, chaqueta de mezclilla
function narrator(t,x,y,o){const INK='#111';g.save();g.translate(x,y);ell(0,8,165,30,'rgba(70,40,10,.25)');if(o.flip)g.scale(-1,1);
  const w=o.walk,b=4*Math.sin(t*2.3)+(w?-14*Math.abs(Math.sin(t*10)):0);
  for(const d of[-1,1]){const sw=w?Math.sin(t*10+(d>0?3.14:0)):0,fx=d*48+sw*70,fy=-22-Math.max(0,sw)*32;line([[d*30,-285+b],[d*42+sw*30,-160],[fx,fy]],24,INK);ell(fx+18,fy+4,46,23,INK);ell(fx+18,fy+2,36,15,'#e8262f')}
  g.translate(0,b);
  shape([[-72,-520],[72,-520],[100,-270],[-100,-270]],'#3f7fd0',12);shape([[-34,-522],[34,-522],[42,-270],[-42,-270]],'#ffd23f',7);line([[-72,-520],[-20,-455]],10,INK);line([[72,-520],[20,-455]],10,INK);
  const[hl,hr]=o.hands;for(const[d,h]of[[-1,hl],[1,hr]]){const sh=[d*66,-492],el=[(sh[0]+h[0])/2+d*42,(sh[1]+h[1])/2+34];line([sh,el,h],22,INK);line([sh,el],46,INK);line([sh,el],30,'#3f7fd0');ell(h[0],h[1],30,26,INK);ell(h[0]+d*20,h[1]-20,10,20,INK,d*.7)}
  g.translate(0,-690);g.rotate(o.tilt);
  g.beginPath();g.ellipse(0,0,168,172,0,0,7);g.fillStyle='#fff';g.fill();g.lineWidth=15;g.strokeStyle=INK;g.stroke();
  const lk=w?38:0,blink=((t+.4)%3.1)<.12,m=o.mood;
  for(const d of[-1,1]){const ex=d*60+lk,ey=2;
    if(blink||m==='happy')line([[ex-22,ey+4],[ex,ey-8],[ex+22,ey+4]],11,INK);else{const big=m==='wow'?1.25:1;ell(ex,ey,18*big,27*big,INK);ell(ex-5,ey-10,6,8,'#fff')}
    const br=m==='worry'?[-58,-78]:m==='wow'?[-76,-80]:m==='serious'?[-62,-46]:[-58,-60];line([[ex+d*26,br[0]],[ex-d*20,br[1]]],11,INK);
    g.beginPath();g.roundRect(ex-42,ey-40,84,80,24);g.lineWidth=9;g.strokeStyle=INK;g.stroke()}
  line([[-18+lk,-6],[18+lk,-6]],9,INK);
  const mx=lk,my=88,v=o.mouth,fill=(rx,ry,teeth,tongue)=>{g.save();g.beginPath();g.ellipse(mx,my,rx,ry,0,0,7);g.fillStyle='#5c1a2e';g.fill();g.clip();if(tongue)ell(mx,my+ry,rx*.7,ry*.55,'#ff7b8a');if(teeth){g.fillStyle='#fff';g.fillRect(mx-rx,my-ry,rx*2,ry*.55)}g.restore();g.beginPath();g.ellipse(mx,my,rx,ry,0,0,7);g.lineWidth=9;g.strokeStyle=INK;g.stroke()};
  if(v==='A')fill(42,40,true,true);else if(v==='E')fill(46,23,true,false);else if(v==='O')fill(28,35,false,true);else if(v==='U')fill(18,21,false,false);
  else if(v==='F'){fill(36,13,true,false)}else if(v==='M')line([[mx-32,my],[mx+32,my]],11,INK);
  else line(m==='worry'?[[mx-30,my+12],[mx,my-2],[mx+30,my+12]]:[[mx-38,my-8],[mx-14,my+10],[mx+14,my+10],[mx+38,my-8]],11,INK);
  // gorra hacia atras
  shape([[-140,-90],[-250,-62],[-232,-24],[-132,-46]],'#c41f27',11);g.beginPath();g.ellipse(0,-66,172,122,0,3.14,6.28);g.closePath();g.fillStyle='#e8262f';g.fill();g.lineWidth=13;g.strokeStyle=INK;g.stroke();
  g.beginPath();g.arc(0,-68,50,3.14,6.28);g.fillStyle='#fff';g.fill();g.stroke();for(let i=-1;i<=1;i++)ell(i*24,-78+Math.abs(i)*5,20,16,'#3a2316');line([[-52,-68],[52,-68]],16,INK);ell(0,-190,17,11,INK);g.restore()}
const G={rest:[[-150,-300],[150,-300]],open:[[-240,-400],[240,-400]],one:[[-150,-300],[215,-560]],point:[[-150,-300],[260,-470]],chest:[[-150,-300],[20,-400]],think:[[-60,-430],[55,-520]],up:[[-250,-640],[250,-640]]};
const mix=(a,b,k)=>a.map((h,i)=>[lp(h[0],b[i][0],k),lp(h[1],b[i][1],k)]);
// guion de actuacion: [desde, gesto, cara]
window.draw=t=>{const{S,END,words,cay}=P;let i=0;for(let k=1;k<4;k++)if(t>=S[k]-.2)i=k;
  const acts=[[0,'rest',''],[S[0],'open','wow'],[S[0]+1.6,'point',''],[S[0]+2.7,'one','happy'],[S[0]+3.4,'rest',''],
    [S[1]-.2,'open',''],[S[1]+1.3,'point','wow'],[S[1]+2.6,'up','wow'],[S[1]+3.7,'think','worry'],
    [S[2]-.2,'chest','serious'],[S[2]+1.2,'point','happy'],[S[2]+2.6,'one',''],[S[2]+3.8,'open',''],
    [S[3]-.2,'one','serious'],[cay-.45,'point','serious'],[cay,'up','wow'],[cay+.9,'open','happy'],[cay+1.8,'point','']];
  let a=0;while(a+1<acts.length&&t>=acts[a+1][0])a++;const cur=acts[a],prev=acts[Math.max(0,a-1)];
  const k=sm((t-cur[0])/.28),hands=mix(G[prev[1]],G[cur[1]],k).map(([x,y],n)=>[x+7*Math.sin(t*3+n*2),y+9*Math.sin(t*2.6+n)]);
  // camara: cada escena empuja suave; algunos planos cercanos
  const u=t-(i?S[i]-.2:0),close=(i===1&&u>3.9)||(i===3&&t>cay+1.8);const z=(1+.02*u)*(close?1.28:1);
  g.save();g.translate(540,1150);g.scale(z,z);g.translate(-540,-1150-(close?-40:0));
  scene(i,t);
  const walkIn=i===0?cl(t/.9):i===2?cl((t-S[2]+.2)/1):1,x=i===2?lp(-220,400,walkIn):i===0?lp(1300,470,walkIn):i===1?470:380;
  narrator(t,x,1660,{walk:walkIn<1,flip:i===0&&walkIn<1,hands:walkIn<1?G.rest:hands,mouth:P.mouth[Math.round(t*30)]||'-',mood:cur[2],tilt:.045*Math.sin(t*1.7)+(k<1?.05*Math.sin(k*3.14):0)});
  g.restore();
  // subtitulo de una palabra
  let w=null;for(const x of words)if(t>=x[1])w=x;
  if(w&&t<w[2]+.35){const q=pop(t-w[1]+.05);g.save();g.translate(540,1790);g.scale(q,q);g.font='900 92px "DejaVu Sans"';g.textAlign='center';const m=g.measureText(w[0]).width+60;g.fillStyle='#ffd814';g.beginPath();g.roundRect(-m/2,-90,m,120,20);g.fill();g.fillStyle='#111';g.fillText(w[0],0,0);g.restore()}
  const f=u<.18&&i?1-u/.18:0;if(f){g.fillStyle=`rgba(255,255,255,${f})`;g.fillRect(0,0,W,H)}
  if(t>END-.3){g.fillStyle=`rgba(0,0,0,${cl((t-END+.3)/.3)})`;g.fillRect(0,0,W,H)}
};
