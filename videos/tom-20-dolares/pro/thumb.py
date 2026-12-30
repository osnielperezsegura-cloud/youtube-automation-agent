import base64
from playwright.sync_api import sync_playwright
from rec import open_
JS='''v=>{T=1;PUNCH=1;const bg=()=>{g.drawImage(SKY,0,0);g.fillStyle='rgba(25,10,55,.3)';g.fillRect(0,0,1920,1080)};
 const rayos=(x,y,c1,c2)=>{for(let i=0;i<28;i++){const a=i*.2244;g.beginPath();g.moveTo(x,y);g.arc(x,y,2200,a,a+.1122);g.fillStyle=i%2?c1:c2;g.fill()}};
 const big=(s,x,y,z,col,rot=0)=>txt(s,x,y,z,col,1,rot);
 if(v===0){bg();g.save();g.beginPath();g.moveTo(0,0);g.lineTo(1060,0);g.lineTo(860,1080);g.lineTo(0,1080);g.clip();rayos(960,420,'#ffb02e','#f7932a');g.restore();
   g.save();g.beginPath();g.moveTo(1060,0);g.lineTo(1920,0);g.lineTo(1920,1080);g.lineTo(860,1080);g.clip();rayos(960,420,'#4b4d80','#34355c');g.restore();
   sneaker(350,520,2.0,-.2);
   chars(()=>{person(1450,800,1.0,1,false);person(1800,800,1.0,4,false);person(1620,1010,1.55,0,false)});
   hero(950,1185,1.45,{mood:'sad',lx:.9,brow:14,tilt:-.06,R:GEST.think,L:[-255,-440,'grip'],m:'O',op:.55});
   burst(200,180,165,'#e11d2e');say('$20',200,180,128,'#fff');
   const G=g.createLinearGradient(0,620,0,1080);G.addColorStop(0,'rgba(11,6,18,0)');G.addColorStop(.45,'rgba(11,6,18,.75)');G.addColorStop(1,'rgba(11,6,18,.92)');g.fillStyle=G;g.fillRect(0,620,1920,460);
   big('¿ZAPATILLAS',960,790,185,'#fff',-.02);big('O 10 COMIDAS?',960,970,185,'#ffd814',-.02)}
 else{bg();rayos(960,560,'rgba(255,216,20,.22)','rgba(255,216,20,0)');
   chars(()=>{[[1050,640],[1310,640],[1570,640],[1180,850],[1440,850],[1700,850],[1050,1070],[1310,1070],[1570,1070]].forEach(([x,y],i)=>person(x,y,.62,i+1,true));person(1790,1090,.66,0,true)});
   for(const[x,y]of[[1070,690],[1340,900],[1580,690],[1770,1010],[1190,1010]])plate(x,y,.8);
   hero(430,1330,1.55,{mood:'wow',lx:.6,R:GEST.point,op:.8,m:'A'});
   big('CON SOLO $20',960,150,170,'#fff',-.02);big('¡COMEN 10!',1300,370,150,'#ffd814',.03)}
 g.lineWidth=28;g.strokeStyle='#ffd814';g.strokeRect(14,14,1892,1052);
 const o=document.createElement('canvas');o.width=1280;o.height=720;o.getContext('2d').drawImage(c,0,0,1280,720);return o.toDataURL('image/jpeg',.93)}'''
with sync_playwright() as p:
    br,pg,errs,d=open_(p)
    for v,n in ((0,'A'),): open(f'/home/user/miniatura-{n}.jpg','wb').write(base64.b64decode(pg.evaluate(JS,v).split(',')[1]))
    br.close()
