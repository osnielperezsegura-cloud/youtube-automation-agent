// Un solo conflicto: la hoja a medio arrancar. Media hoja viva, media hoja gris. Vale en horizontal y vertical.
fondo3('cuarto',2,1.1);g.fillStyle=rgr(W*.3,H*.4,W*.8,'rgba(255,190,90,.55)','rgba(60,10,90,.35)');g.fillRect(0,0,W,H);
duo(HOR?[1.95,385,350,1330,500]:'elena',{t:1,susto:1,pena:1,em:.55},1,{luz:'cuarto',borde:.8});luces3('cuarto',.6);
const X=HOR?470:540,Y=HOR?430:330,k=HOR?1:.72,hoja=(x,r,col,lado,fn)=>en(x,Y,k,()=>{const p=new Path2D(),n=9;p.moveTo(lado*300,-330);p.lineTo(lado*300,330);for(let i=0;i<=n;i++)p.lineTo((i%2?16:-16)*1.2,330-660*i/n);p.closePath();g.save();g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=40;g.shadowOffsetY=24;g.fillStyle=lgr(0,-330,0,330,...col);g.fill(p);g.restore();g.save();g.clip(p);for(let i=0;i<9;i++)stroke(`M-310 ${-250+i*70}H310`,4,'rgba(60,90,160,.25)');fn();g.restore();stroke(p,12,'#1a0d20')},r);
hoja(X-26,-.1,['#fff8dc','#ffd98a'],-1,()=>{cel(P('M-155 90C-300 -20 -250 -130 -155 -50C-60 -130 -10 -20 -155 90Z'),'#ff5f9a','#b3164f',{dx:14,dy:-14,lw:12});di('amigas',-155,190,80,'#7a2a4a',MAR)});
hoja(X+46,.13,['#c9c9d4','#8d8d9c'],1,()=>di('?',150,10,330,'rgba(40,40,60,.55)',ANT));
grito('¿LA ARRANCO?',HOR?600:540,HOR?920:1560,HOR?230:240,AMA,9,-.03,{max:HOR?1080:980});vineta(.35);
