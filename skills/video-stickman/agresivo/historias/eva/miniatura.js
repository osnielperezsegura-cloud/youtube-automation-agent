// miniaturas de eva (1920x1080, se reducen a 1280x720). Una idea por opcion.
const gran=(s,x,y,z,c,r=0)=>{g.save();g.translate(x,y);g.rotate(r);g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.font=`${z}px "${LIT}"`;g.strokeStyle='#150a20';g.lineWidth=z*.26;g.strokeText(s,0,z*.05);g.strokeStyle='#fff';g.lineWidth=z*.05;g.fillStyle=c;g.fillText(s,0,0);g.restore()};
const mitad=(k,f)=>{g.save();g.beginPath();g.moveTo(k?1040:-10,-10);g.lineTo(k?1930:1040,-10);g.lineTo(k?1930:880,1090);g.lineTo(k?880:-10,1090);g.closePath();g.clip();f();g.restore()};
window.mini=(k)=>{T=1;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';g.clearRect(0,0,W,H);
 const t=1,raja=()=>{stroke('M1040 -20L880 1100',34,INK);stroke('M1040 -20L880 1100',16,'#fff')};
 if(k==='A'){ // Eva dice que no / Tom se borra
  mitad(0,()=>{g.drawImage(fon('jar'),0,0);rayos(560,330,'rgba(255,245,190,.5)','rgba(255,245,190,0)');PE(t,'eva',330,1380,1.6,{mood:'smile',lx:1,cierra:0,R:[250,-400,'open']},'#fff0c0',1);fruta(770,555,1.7,{luz:1})});
  mitad(1,()=>{g.drawImage(fon('ciu4'),0,0);osc(.45,'40,14,80');grietas(820);glow(1420,560,700,'rgba(190,130,255,.9)',.8);const v=layer(()=>{TO(t,1420,1450,1.62,'miedo',{mood:'wow',lx:-.6},1,'#e0c0ff',1);const q=g.createLinearGradient(0,760,0,1060);q.addColorStop(0,'rgba(0,0,0,1)');q.addColorStop(1,'rgba(0,0,0,0)');g.globalCompositeOperation='destination-in';g.fillStyle=q;g.fillRect(0,0,W,H);g.globalCompositeOperation='source-over'});g.drawImage(v,0,0);for(let i=0;i<46;i++){g.fillStyle=i%3?'#e0c0ff':'#fff';const z=7+17*rnd(i);g.fillRect(1160+540*rnd(i+5),850+210*rnd(i+9),z,z)}});raja();
  gran('NO',690,160,250,'#8dff5a',-.04);gran('¿Y YO?',1440,118,180,'#ffd814',.03)}
 if(k==='B'){ // la manzana entera y el mundo roto
  g.drawImage(fon('ciu4'),0,0);osc(.42,'40,14,80');grietas(800);glow(1330,520,900,'rgba(255,200,90,.95)',.95);rayos(1330,520,'rgba(255,230,140,.35)','rgba(255,230,140,0)');fruta(1330,560,4.3,{luz:1});TO(t,430,1330,1.72,'miedo',{mood:'wow',lx:1},1,'#ffd890',1);gran('SIN MORDER',1180,130,190,'#fff',-.02)}
 if(k==='C'){ // mundo perfecto, Tom borrandose
  g.drawImage(fon('jar'),0,0);rayos(960,200,'rgba(255,245,190,.5)','rgba(255,245,190,0)');g.save();g.translate(0,40);leon(1440,760,1.25);g.restore();fruta(1560,300,1.5,{luz:1});TO(t,560,1330,1.8,'hom',{mood:'wow',lx:0},.5,'#fff',1);gran('¿PERFECTO?',1180,130,200,'#ffd814',-.03)}
};
