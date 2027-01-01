// Miniaturas de Mateo. Titulo: «¿Volverías a casa después de 5 años?»
window.MINI={
// A: fuera bajo la lluvia, dentro la cena con un plato de mas
A(){const t=1;g.save();g.translate(960,540);g.scale(1.55,1.55);g.translate(-1180,-470);fachada(t,{dentro:()=>{gente('ab',1150,800,.66,{mood:'smile',lx:.6});heroe(1480,800,.62,{mood:'smile',lx:-.6});cel(box(960,560,700,80,4),'#d88a4a','#8a4a22',{dx:0,dy:-10,lw:9});plato(1150,568,.5,{canto:1});plato(1480,568,.5,{canto:1});glow(1312,540,170,'rgba(255,60,60,1)',.75);plato(1312,548,.66,{canto:1})}});g.restore();
  g.fillStyle=lgr(0,0,1000,0,'rgba(4,6,50,.8)','rgba(4,6,50,0)');g.fillRect(0,0,1920,1080);glow(1180,430,820,'rgba(255,190,70,1)',.4);
  rain(t,1,150);MA(430,1560,1.72,{mood:'sad',lx:.9,ly:-.1,llora:1},'#ffc860');
  tit('ÚLTIMA',868,215,BLA,9,-.03,{x:1010,max:560});tit('NOCHE',855,215,ROJ,9,-.03,{x:1560,max:500})},
// B: cara gigante y plato con interrogacion
B(){mitad(1,()=>{azul();rain(1,1,140);MA(500,1620,1.9,{mood:'sad',lx:.8,llora:1},'#9ab8ff')});mitad(0,()=>{sol('#ffe08a','#ff8a2a','#7a1a28',1450);plato(1470,640,1.45,{});di('?',1470,655,420,'#e0243a')});raya();
  tit('ÚLTIMA',150,190,BLA,9,-.04,{x:1400,max:900});tit('NOCHE',935,190,ROJ,9,-.04,{x:1430,max:900})}
};
window.mini=k=>{T=2;PUNCH=1;ID='';NT=0;window.PRE=null;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';g.fillStyle='#150a20';g.fillRect(0,0,W,H);MINI[k]();vineta(.3)};
