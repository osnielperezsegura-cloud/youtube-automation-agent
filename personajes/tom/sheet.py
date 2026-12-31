import base64
from playwright.sync_api import sync_playwright
JS=r'''()=>{const c=document.querySelector('canvas');window.g=c.getContext('2d');window.T=1;
const F='"DejaVu Sans"';
const t=(s,x,y,z=30,col='#241438',al='left',w=900)=>{g.fillStyle=col;g.font=`${w} ${z}px ${F}`;g.textAlign=al;g.textBaseline='middle';g.fillText(s,x,y)};
const box=(x,y,w,h,title)=>{g.fillStyle='#fff';g.strokeStyle='#241438';g.lineWidth=5;g.beginPath();g.roundRect(x,y,w,h,24);g.fill();g.stroke();g.fillStyle='#241438';g.beginPath();g.roundRect(x,y,w,64,[24,24,0,0]);g.fill();t(title,x+28,y+34,30,'#ffd814')};
const at=(x,y,s,fn)=>{g.save();g.translate(x,y);g.scale(s,s);fn();g.restore()};
g.fillStyle='#e9e6f2';g.fillRect(0,0,2400,3000);g.fillStyle='#241438';g.fillRect(0,0,2400,170);
t('FICHA TÉCNICA · TOM',60,72,72,'#fff');t('Modelo oficial 1.0 · 20 años · stickman 2D con volumen (2.5D)',62,135,30,'#ffd814');
box(40,200,1000,1240,'CUERPO COMPLETO Y PROPORCIONES');at(470,1360,1.38,()=>tom({mood:'smile',bill:false}));
const Y=v=>1360+v*1.38,mark=(v,s)=>{g.strokeStyle='#9a8fb8';g.lineWidth=2;g.setLineDash([10,8]);g.beginPath();g.moveTo(700,Y(v));g.lineTo(1010,Y(v));g.stroke();g.setLineDash([]);t(s,1010,Y(v)-20,24,'#4a3d6b','right')};
mark(-772,'punta del pelo · 100 %');mark(-676,'cabeza · 87 %');mark(-384,'cuello · 50 %');mark(-190,'cintura · 25 %');mark(0,'suelo · 0 %');
box(1070,200,1290,600,'EXPRESIONES (solo estas 4)');
[['smile','Feliz'],['wow','Sorpresa'],['sad','Triste'],['doubt','Duda']].forEach(([m,n],i)=>{const x=1230+i*320;at(x,560,.82,()=>head({mood:m}));t(n,x,750,30,'#241438','center')});
box(1070,830,1290,610,'GESTOS');
[['rest','Reposo'],['point','Señalar'],['chest','Corazón'],['think','Pensar'],['fist','Puño']].forEach(([k,n],i)=>{const x=1215+i*252;at(x,1360,.55,()=>tom({bill:false,R:GEST[k],mood:k==='chest'?'sad':k==='think'?'doubt':'smile'}));t(n,x,1405,26,'#241438','center')});
box(40,1470,1400,420,'BOCAS PARA SINCRONIZAR LABIOS');
[['M','M / P / B',.5],['A','A',1],['E','E / I',.8],['O','O',1],['U','U',.8]].forEach(([m,n,op],i)=>{const x=180+i*280;at(x,1680,.6,()=>head({m,op}));t(n,x,1845,28,'#241438','center')});
box(1470,1470,890,420,'MANOS (dedos simples)');
[['fist','Puño'],['open','Abierta'],['point','Índice'],['grip','Agarre']].forEach(([k,n],i)=>{const x=1590+i*215;at(x,1700,1.5,()=>hand(0,0,k,-1.57));t(n,x,1845,28,'#241438','center')});
box(40,1920,2320,360,'PALETA OBLIGATORIA');
[['#fffdf8','Piel / pelo'],['#c9c2d8','Sombra piel'],['#2a1408','Contorno'],['#4a4b5a','Sudadera'],['#1d1e28','Sombra sudad.'],['#ffffff','Camisa'],['#3d4257','Pantalón'],['#3a3b48','Mochila'],['#17171f','Correas'],['#565a6b','Zapatillas'],['#140a04','Pupilas'],['#e8433f','Lengua']].forEach(([h,n],i)=>{const x=70+i*190;g.fillStyle=h;g.beginPath();g.roundRect(x,2015,165,130,16);g.fill();g.strokeStyle='#241438';g.lineWidth=4;g.stroke();t(n,x+82,2185,22,'#241438','center');t(h,x+82,2230,22,'#4a3d6b','center',700)});
box(40,2310,1140,650,'SIEMPRE');box(1220,2310,1140,650,'NUNCA');
['Cabeza grande, redonda y blanca','Pelo blanco en puntas, con la misma silueta','Ojos grandes: pupila negra con dos brillos','Cejas negras gruesas: dan la emoción','Sin nariz y sin orejas','Sudadera negra-gris abierta en V, camisa blanca','Cordones blancos y mochila negra con correas','Pantalón corto oscuro y zapatillas sencillas','Brazos y piernas finos y blancos','Contorno oscuro grueso y sombra suave'].forEach((s,i)=>t('✔  '+s,75,2420+i*54,30,'#1d6b2a','left',700));
['Humano realista ni 3D hiperrealista','Estilo anime o manga','Cambiar el color blanco de piel y pelo','Cambiar proporciones o el tamaño de la cabeza','Cambiar el peinado o el número de puntas','Poner nariz, barba u orejas','Cambiar la ropa o sus colores','Quitar la mochila','Dedos detallados o manos realistas','Contornos finos o sin contorno'].forEach((s,i)=>t('✘  '+s,1255,2420+i*54,30,'#b0141f','left',700));
return c.toDataURL('image/png')}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.set_content('<canvas width=2400 height=3000></canvas>');pg.add_script_tag(path='tom.js')
    open('ficha-tom.png','wb').write(base64.b64decode(pg.evaluate(JS).split(',')[1]));assert not errs,errs;b.close()
