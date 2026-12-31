// Shorts 1080x1920 a partir de las tomas horizontales: vuelve a encuadrar cada toma, recoloca los rotulos arriba y los subtitulos en zona segura.
// S={tramos:[[ini,fin]...] en segundos del video largo, gancho:[lineas], aviso:{t,txt}, marco:{toma:[x,ancho,y]}, adelanta:{toma:s}, quita:[rotulos que sobran], extra:{toma:[[texto,color,desde s de la toma]]}}
{const V=document.createElement('canvas');V.width=1080;V.height=1920;window.V=V;const v=V.getContext('2d'),M=buf(1080,1920),A2=buf(1080,1920);let S,FR={},ROT=[];
v.imageSmoothingQuality='high';
tit=(s,y,z,col,q,r=-.03,o={})=>{if((S.quita||[]).includes(s))return;ROT.push([s,z,col,q,r,y])};
const toma=t=>{let i=0;P0.tomas.forEach((s,k)=>{if(t>=s.t)i=k});return i};
const pinta=t=>{const i=toma(t),s=P0.tomas[i],u=t-s.t,d=(P0.tomas[i+1]?P0.tomas[i+1].t:P0.END)-s.t;T=t+1;ROT=[];g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';g.fillStyle='#150a20';g.fillRect(0,0,W,H);g.save();{const e=(S.adelanta||{})[s.id]||0;SC[s.id](t+e*Math.max(0,1-u/1.2),u,d,cl(u/d));((S.extra||{})[s.id]||[]).forEach((e,i)=>tit(e[0],100+i*200,220,e[1]?ORO:BLA,u-e[2]))};g.restore();return{s,i,u,d}};
// encuadre fijo por toma: las caras quedan entre los rotulos y los subtitulos
const marco=(s,d)=>{if(FR[s.id])return FR[s.id];const o=(S.marco||{})[s.id];let F=[],nt=0;for(const k of[.25,.5,.75,.95]){MIDE={t:[],c:[]};pinta(s.t+d*k);F.push(...MIDE.c);nt=Math.max(nt,ROT.length)}MIDE=null;const arr=nt?[0,560,700,790][Math.min(3,nt)]:330;let k,x,y;
  if(o){k=1080/o[1];x=540-o[0]*k;y=(o[2]||850)-540*k}
  else if(F.length){const X0=Math.min(...F.map(f=>f[0])),X1=Math.max(...F.map(f=>f[2])),Y0=Math.min(...F.map(f=>f[1])),Y1=Math.max(...F.map(f=>f[3]));k=Math.max(.62,Math.min(1.5,900/(X1-X0),(1235-arr)/(Y1-Y0)));x=540-(X0+X1)/2*k;y=Math.min(1235-Y1*k,Math.max(arr-Y0*k,(arr+1235)/2-(Y0+Y1)/2*k));}
  else{k=1080/1500;x=540-960*k;y=850-540*k}
  k=Math.max(k,1150/1920);x=Math.min(-32,Math.max(1112-1920*k,x));return FR[s.id]={k,x,y,arr,nt}};
window.prepara=s=>{S=s;P0.words.forEach(q=>q[0]=q[0].replace(/[«»]/g,''));FR={};let o=0;S.t=S.tramos.map(([a,b])=>{const q=[o,a,b];o+=b-a;return q});S.dur=o;for(const[,a,b]of S.t)for(let i=toma(a+.02);i<=toma(b-.02);i++){const x=P0.tomas[i];marco(x,(P0.tomas[i+1]?P0.tomas[i+1].t:P0.END)-x.t)}return[o,FR]};
window.short=(q)=>{let n=0;S.t.forEach((x,i)=>{if(q>=x[0])n=i});const[o,a]=S.t[n],t=a+q-o,R=pinta(t),f=marco(R.s,R.d),ini=Math.max(R.s.t,a),u=t-ini;
  let h=9,hn=0;P0.golpes.forEach((x,k)=>{if(t>=x&&x>=a-.05&&t-x<h){h=t-x;hn=k}});const cal=R.s.calma,boom=cl(1-h/.3),hit=q>.3?cl(1-u/.26):0,z=1+.10*hit*hit+.07*boom*boom+.018*Math.min(3,u),sk=(cal?.2:1)*(16*hit*hit+20*boom*boom);
  v.setTransform(1,0,0,1,0,0);v.globalAlpha=1;v.globalCompositeOperation='source-over';v.filter='none';v.fillStyle='#150a20';v.fillRect(0,0,1080,1920);
  const m=M.getContext('2d');m.globalCompositeOperation='copy';m.imageSmoothingQuality='high';const zx=540,zy=(f.arr+1235)/2,k=f.k*z,x=zx-(zx-f.x)*z+sk*Math.sin(q*97),y=zy-(zy-f.y)*z+sk*Math.cos(q*83);m.drawImage(c,x,y,W*k,H*k);
  // por arriba y por abajo la escena continua: se estira su borde
  {const y1=y+H*k;v.filter='blur(5px)';if(y>0)v.drawImage(c,0,2,W,8,x,-40,W*k,y+130);if(y1<1920)v.drawImage(c,0,H-12,W,8,x,y1-90,W*k,2060-y1);v.filter='none'}
  m.globalCompositeOperation='destination-in';const G=m.createLinearGradient(0,y,0,y+H*k),e=36/(H*k);G.addColorStop(0,'rgba(0,0,0,0)');G.addColorStop(e,'#000');G.addColorStop(1-e,'#000');G.addColorStop(1,'rgba(0,0,0,0)');m.fillStyle=G;m.fillRect(0,0,1080,1920);v.drawImage(M,0,0);if(y+H*k<1900){const y1=y+H*k,D=v.createLinearGradient(0,y1-190,0,y1+90);D.addColorStop(0,'rgba(18,6,40,0)');D.addColorStop(1,'rgba(18,6,40,.88)');v.fillStyle=D;v.fillRect(0,y1-190,1080,2200)}
  const g0=g;g=v;g.save();g.fillStyle=lgr(0,0,0,560,'rgba(14,4,34,.72)','rgba(14,4,34,0)');g.fillRect(0,0,1080,560);g.fillStyle=lgr(0,1180,0,1920,'rgba(14,4,34,0)','rgba(14,4,34,.8)');g.fillRect(0,1180,1080,740);
  motas(q,'255,235,180',22);
  if(h<.42&&!cal){const col=['255,255,255','255,216,20','255,70,80','60,220,255'][hn%4];speed(q,col,540,850,.8*(1-h/.42));trozos(540,820,h,14)}
  // rotulos: uno debajo de otro, en la franja de arriba
  const L=[...ROT].filter(l=>l[3]>-1.2||q>2.6).sort((p,r)=>p[5]-r[5]).slice(0,3),al=L.map(l=>Math.min(190,Math.max(110,l[1]*.8))),gan=q<(S.gancho_t||2.6)?S.gancho:null;let yy=L.length===1?390:L.length===2?300:270;
  if(!gan)L.forEach((l,i)=>{letras(l[0],540,yy+al[i]/2-60,al[i],l[2],l[3],l[4],{max:930});yy+=al[i]*1.12});
  if(gan)gan.forEach((s,i)=>letras(s,540,300+i*165,150,i%2?ORO:BLA,q+.5,-.03,{max:930}));
  g.restore();
  const cop=()=>{const w=A2.getContext('2d');w.globalCompositeOperation='copy';w.drawImage(V,0,0);return A2};
  if(q>.3){const tr=ini>R.s.t+.01?'glitch':R.s.tr;if(/latigo|barras|giro/.test(tr)&&u<.24){const p=1-out(u/.24),w=cop(),dy=(R.i%2?1:-1)*1920*p;for(let n=5;n>=0;n--){v.globalAlpha=n?.22:1;v.drawImage(w,0,dy+n*90*p);v.drawImage(w,0,dy+n*90*p-Math.sign(dy||1)*1920)}v.globalAlpha=1}
    if(tr==='glitch'&&u<.24){const p=1-u/.24,w=cop();for(let n=0;n<14;n++){const Y=rnd(n+Math.floor(q*30))*1860,hh=20+100*rnd(n+5);v.drawImage(w,0,Y,1080,hh,(rnd(n+9+Math.floor(q*30))-.5)*240*p,Y,1080,hh)}}
    if(tr!=='corte'&&u<.1){v.fillStyle=`rgba(255,255,255,${.45*(1-u/.1)})`;v.fillRect(0,0,1080,1920)}}
  v.save();v.translate(540,1345);v.scale(.9,.9);v.translate(-960,0);subtitulos(t,0);v.restore();
  // aviso mudo hacia el video largo, 3 s
  const w=q-S.aviso.t;if(w>0&&w<3){const p=pop(w)*(1-sm((w-2.7)/.3));en(470,S.aviso.y||1500,p,()=>{cel(box(-400,-58,800,116,58),'#ffffff','#d8d0ee',{dx:12,dy:-10,lw:10});cel(circ(-338,0,40),'#ff3b3b','#a80f1c',{dx:6,dy:-6,lw:7});g.fillStyle='#fff';g.fill(P('M-350 -20L-318 0L-350 20Z'));di(S.aviso.txt,44,3,43,'#1a0d20')})}
  const fin=S.dur-q;if(fin<.1){v.fillStyle=`rgba(0,0,0,${1-fin/.1})`;v.fillRect(0,0,1080,1920)}
  g=g0};
}
