import asyncio, os, json, subprocess, numpy as np, certifi
if os.path.exists('/root/.ccr/ca-bundle.crt'): certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
import edge_tts
# (quien, texto, escena, parametro)
S=[
('n','Tom solo tenía veinte dólares... y un sueño.','intro',0),
('t','¡Mis zapatillas! ¡Y hoy están de oferta a veinte dólares!','dream',0),
('n','Pero de camino a la tienda vio algo que le apretó el corazón. Un anciano que no había comido en todo el día. Y no era el único.','hunger',0),
('t','Son diez personas... y yo solo tengo veinte dólares. Eso es muy poco para ayudar.','doubt',0),
('n','¿Seguro? Antes de decidir, hagamos cuentas. Con precios reales.','plan',0),
('t','A ver. Primero, arroz. Dos libras cuestan dos dólares con veintitrés.','shop',1),
('n','Agrega una libra de frijoles secos: un dólar con sesenta y dos.','shop',2),
('t','¿Y algo de carne? Cuatro libras de muslos y piernas de pollo: seis con setenta y nueve.','shop',3),
('n','De postre, diez bananas: unos dos dólares con veintiséis.','shop',4),
('t','¿Y para tomar? Un paquete de cuarenta botellas de agua: cinco con treinta y siete.','shop',5),
('n','Total: dieciocho dólares con veintisiete centavos. Todavía te sobra para sal, aceite y algún impuesto.','total',0),
('t','¡Con eso cocino para diez! Aunque necesito una cocina y algunas horas.','cook',0),
('n','Así es. No es solo dinero. También es tu tiempo y tus manos.','cook',1),
('n','Imagínalo. El primer plato, para el anciano. Luego otro, y otro...','serve',0),
('n','Diez personas con un plato caliente, una fruta y cuatro botellas de agua cada una.','serve',1),
('t','¿Diez personas? ¿Con lo que cuestan unas zapatillas?','serve',2),
('n','Diez personas. Y hay más maneras. Según Feeding America, un dólar ayuda a proveer diez comidas. Veinte dólares: doscientas.','opt',1),
('t','¿Doscientas comidas? ¿Qué más se puede hacer?','opt',1),
('n','Con la Against Malaria Foundation puedes pagar tres o cuatro mosquiteros contra la malaria.','opt',2),
('n','Puedes armar cinco o seis bolsas de ayuda, con cosas básicas para la calle.','opt',3),
('n','Y si eres cristiano, hay ministerios que con veinte dólares entregan dos Biblias.','opt',4),
('t','¿Y lo que no puedo hacer?','cannot',0),
('n','No vas a pagar un alquiler, ni una operación, ni acabar con el hambre. Un plato quita el hambre de hoy, no la de toda la vida.','cannot',3),
('t','Entonces mañana tendrán hambre otra vez...','doubt',1),
('n','Por eso no tienes que hacerlo solo. Si diez amigos ponen veinte dólares, ya no son diez platos. Son cien.','friends',0),
('t','Lo que tengo no es tan poco como pensaba.','friends',1),
('n','Tom todavía tiene sus veinte dólares en la mano. Las zapatillas lo esperan. Y diez personas también.','doubt',2),
('t','Ya sé lo que voy a hacer.','intro',1),
('n','Y tú, ¿qué harías con veinte dólares?','end',0),
]
VOZ={'n':('es-US-AlonsoNeural','+2%','+0Hz'),'t':('es-MX-JorgeNeural','+5%','+12Hz')}
async def main():
    for i,(w,t,_,_) in enumerate(S):
        v,r,p=VOZ[w]
        await edge_tts.Communicate(t,v,rate=r,pitch=p,proxy=os.environ.get('HTTPS_PROXY')).save(f'f{i:02}.mp3')
asyncio.run(main())
T=0.4; segs=[]; track=[np.zeros(int(T*24000),np.int16)]
for i,(w,t,sc,pa) in enumerate(S):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'f{i:02}.mp3','-f','s16le','-ac','1','-ar','24000','-'],capture_output=True).stdout,np.int16)
    gap=1.6 if (sc,pa) in (('total',0),('serve',1),('hunger',0)) else .35
    pad=np.zeros(int(gap*24000),np.int16); d=len(a)/24000
    e=[float(np.sqrt((a[j:j+1000].astype(float)**2).mean())) for j in range(0,len(a),1000)]; m=max(e)
    segs.append({'w':w,'txt':t,'sc':sc,'p':pa,'a':T,'d':d,'end':T+d+gap,'env':[round(x/m,2) for x in e]})
    track+= [a,pad]; T+=d+gap
track.append(np.zeros(int(2*24000),np.int16)); segs[-1]['end']+=2
np.concatenate(track).tofile('voz.raw')
open('segs.js','w').write('const SEG='+json.dumps(segs,ensure_ascii=False))
print('segundos',round(T+2,1))
