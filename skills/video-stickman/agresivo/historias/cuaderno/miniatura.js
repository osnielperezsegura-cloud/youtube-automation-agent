// Miniaturas de «El cuaderno»: tres ideas para la prueba A/B/C de YouTube. window.MINI[letra]()
window.MINI={
// A: el secreto. Tom asustado con el cuaderno, el abuelo sonrie detras
A(){bg('#ffd257','#ee6a1c','#5a1030');rayos(1180,480,'rgba(255,255,220,.55)','rgba(255,255,220,0)',18,0);
  gente('ab',1640,1500,1.5,{mood:'smile',lx:-1,ly:.2});glow(1130,640,620,'rgba(255,240,150,1)',.7);
  heroe(1120,1500,1.72,{mood:'wow',lx:-.4,ly:.9,m:'O',op:.45,R:[95,-265,'open'],L:[-190,-250,'open']});cuad(770,860,.8,{a:-.14,k:9,brillo:.5});
  tit('¿PARA',185,250,BLA,9,-.05,{x:400,max:640});tit('QUÉ?',450,350,ROJ,9,-.05,{x:395,max:640})},
// B: dia 1 frente a hoy
B(){mitad(1,()=>{bg('#fff0b0','#ffb23a','#c85a1a');rayos(430,560,'rgba(255,255,230,.6)','rgba(255,255,230,0)',16,0);gente('ab',290,1450,1.42,{mood:'smile',lx:1,ly:.6,R:[170,-250,'open'],L:[-118,-205,'fist']});en(690,850,1.35,()=>bebe(0))});
  mitad(0,()=>{g.save();g.translate(480,0);bg('#ff2a48','#8a0a34','#1c0418');rayos(1000,640,'rgba(255,190,120,.28)','rgba(255,120,80,0)',16,0);g.restore();micro(1170,1230,1.25,430);heroe(1530,1570,1.55,{mood:'wow',lx:-.8,ly:.3,m:'O',op:.75,R:[165,-470,'open'],L:[-165,-470,'open']});for(const[x,y]of[[1262,470],[1800,440],[1850,600]])gota(x,y,34)});raya();
  tit('DÍA 1',165,230,ORO,9,-.05,{x:440,max:700});tit('HOY',160,230,BLA,9,-.05,{x:1500,max:700})},
// C: el abuelo guarda el secreto a espaldas de Tom
C(){bg('#b98cff','#5a2cc0','#1c0840');rayos(600,620,'rgba(255,230,150,.5)','rgba(255,220,120,0)',18,0);
  heroe(1560,1500,1.3,{mood:'smile',lx:1});glow(600,640,620,'rgba(255,220,110,1)',.6);
  gente('ab',640,1600,1.72,{mood:'smile',lx:1,ly:0,R:[34,-392,'point'],L:[-230,-250,'open']});cuad(235,890,.8,{a:-.14,k:9,brillo:.5});
  tit('ÉL NO LO',150,200,BLA,9,-.03,{x:1330,max:1000});tit('SABE',370,260,ORO,9,-.03,{x:1290,max:900})}
};
window.mini=k=>{T=2;PUNCH=1;ID='';NT=0;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';g.fillStyle='#150a20';g.fillRect(0,0,W,H);MINI[k]();vineta(.3)};
