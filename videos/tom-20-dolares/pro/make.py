import asyncio,json,os,subprocess,sys,wave,numpy as np,certifi
if os.path.exists('/root/.ccr/ca-bundle.crt'): certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
import edge_tts
F,SR=30,44100
# (quien, texto, escena, parametro, gestos palabra->gesto)
S=[
('n', 'Tom solo tenía veinte dólares... y un sueño.', 'intro', 0, {'VEINTE': 'show', 'SUEÑO': 'chest'}),
('t', '¡Mis zapatillas! ¡Y hoy están de oferta a veinte dólares!', 'dream', 0, {'MIS': 'both', 'OFERTA': 'point', 'VEINTE': 'fist'}),
('n', 'Pero de camino a la tienda vio algo que le apretó el corazón. Un anciano que no había comido en todo el día. Y no era el único.', 'hunger', 0, {'CORAZÓN': 'chest', 'ANCIANO': 'open', 'ÚNICO': 'think'}),
('t', 'Son diez personas... y yo solo tengo veinte dólares. Eso es muy poco para ayudar.', 'doubt', 0, {'SON': 'point', 'YO': 'chest', 'POCO': 'no', 'AYUDAR': 'think'}),
('n', '¿Seguro? Antes de decidir, hagamos cuentas. Con precios reales.', 'plan', 0, {'SEGURO': 'think', 'CUENTAS': 'show'}),
('t', 'A ver. Primero, arroz. Dos libras cuestan dos dólares con veintitrés.', 'shop', 1, {'PRIMERO': 'point', 'ARROZ': 'show', 'DOS': 'fist'}),
('n', 'Agrega una libra de frijoles secos: un dólar con sesenta y dos.', 'shop', 2, {'FRIJOLES': 'show'}),
('t', '¿Y algo de carne? Cuatro libras de muslos y piernas de pollo: seis con setenta y nueve.', 'shop', 3, {'CARNE': 'show', 'SEIS': 'fist'}),
('n', 'De postre, diez bananas: unos dos dólares con veintiséis.', 'shop', 4, {'BANANAS': 'show'}),
('t', '¿Y para tomar? Un paquete de cuarenta botellas de agua: cinco con treinta y siete.', 'shop', 5, {'TOMAR': 'think', 'CINCO': 'fist'}),
('n', 'Total: dieciocho dólares con veintisiete centavos. Todavía te sobra para sal, aceite y algún impuesto.', 'total', 0, {'TOTAL': 'show', 'SOBRA': 'fist'}),
('t', '¡Con eso cocino para diez! Aunque necesito una cocina y algunas horas.', 'cook', 0, {'DIEZ': 'both', 'COCINA': 'think'}),
('n', 'Así es. No es solo dinero. También es tu tiempo y tus manos.', 'cook', 1, {'TIEMPO': 'show', 'MANOS': 'open'}),
('n', 'Imagínalo. El primer plato, para el anciano. Luego otro, y otro...', 'serve', 0, {'PRIMER': 'point', 'OTRO': 'show'}),
('n', 'Diez personas con un plato caliente, una fruta y cuatro botellas de agua cada una.', 'serve', 1, {'PERSONAS': 'open', 'CUATRO': 'show'}),
('t', '¿Diez personas? ¿Con lo que cuestan unas zapatillas?', 'serve', 2, {'DIEZ': 'both', 'ZAPATILLAS': 'point'}),
('n', 'Diez personas. Y hay más maneras. Según Feeding America, un dólar ayuda a proveer diez comidas. Veinte dólares: doscientas.', 'opt', 1, {'DOSCIENTAS': 'both', 'COMIDAS': 'show'}),
('t', '¿Doscientas comidas? ¿Qué más se puede hacer?', 'opt', 1, {'DOSCIENTAS': 'both', 'COMIDAS': 'show'}),
('n', 'Con la Against Malaria Foundation puedes pagar tres o cuatro mosquiteros contra la malaria.', 'opt', 2, {'TRES': 'show'}),
('n', 'Puedes armar cinco o seis bolsas de ayuda, con cosas básicas para la calle.', 'opt', 3, {'CINCO': 'show'}),
('n', 'Y si eres cristiano, hay ministerios que con veinte dólares entregan dos Biblias.', 'opt', 4, {'DOS': 'show'}),
('t', '¿Y lo que no puedo hacer?', 'cannot', 0, {'NO': 'think'}),
('n', 'No vas a pagar un alquiler, ni una operación, ni acabar con el hambre. Un plato quita el hambre de hoy, no la de toda la vida.', 'cannot', 3, {'NO': 'no', 'HAMBRE': 'open'}),
('t', 'Entonces mañana tendrán hambre otra vez...', 'doubt', 1, {'MAÑANA': 'think', 'HAMBRE': 'chest'}),
('n', 'Por eso no tienes que hacerlo solo. Si diez amigos ponen veinte dólares, ya no son diez platos. Son cien.', 'friends', 0, {'SOLO': 'no', 'DIEZ': 'both', 'CIEN': 'fist'}),
('t', 'Lo que tengo no es tan poco como pensaba.', 'friends', 1, {'POCO': 'chest'}),
('n', 'Tom todavía tiene sus veinte dólares en la mano. Las zapatillas lo esperan. Y diez personas también.', 'doubt', 2, {'ZAPATILLAS': 'point', 'PERSONAS': 'open'}),
('t', 'Ya sé lo que voy a hacer.', 'intro', 1, {'SÉ': 'fist'}),
('n', 'Y tú, ¿qué harías con veinte dólares?', 'end', 0, {'TÚ': 'point', 'QUÉ': 'open'})]
N=len(S); VOZ={'n':('es-US-AlonsoNeural','+4%','+0Hz'),'t':('es-MX-JorgeNeural','+7%','+12Hz')}
async def tts(i,w,txt):
    v,r,p=VOZ[w]; ws=[]
    c=edge_tts.Communicate(txt,v,rate=r,pitch=p,boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY'))
    with open(f'a{i}.mp3','wb') as f:
        async for x in c.stream():
            if x['type']=='audio': f.write(x['data'])
            elif x['type']=='WordBoundary': ws.append([x['text'],x['offset']/1e7,x['duration']/1e7])
    return ws
async def all_(): return [await tts(i,s[0],s[1]) for i,s in enumerate(S)]
W=asyncio.run(all_())
A=[np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'a{i}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32) for i in range(N)]
starts=[];t=.45
for i,a in enumerate(A): starts.append(t); t+=len(a)/SR+(1.5 if S[i][2]=='hunger' or (S[i][2],S[i][3]) in (('total',0),('serve',1),('end',0)) else .3)
END=t+1.0; n=int(END*F); M=int(END*SR)
VIS=dict(a='A',á='A',e='E',é='E',i='E',í='E',y='E',o='O',ó='O',u='U',ú='U',ü='U',m='M',b='M',p='M',f='M',v='M')
voice=np.zeros(M+SR); mouth=[['M',0] for _ in range(n)]; words=[]; cues=[]
for k,(a,s,ws) in enumerate(zip(A,starts,W)):
    who,txt,_,_,G=S[k]; voice[int(s*SR):int(s*SR)+len(a)]+=a
    ref=np.percentile(np.abs(a),95); cues.append([s-.1,'rest' if who=='n' else 'open']); pos=0
    for w,o,d in ws:
        # conservar la puntuacion del guion en los subtitulos
        j=txt.lower().find(w.lower(),pos); shown=w
        if j>=0:
            e=j+len(w)
            while e<len(txt) and txt[e] in '.,:;!?': e+=1
            b=j-1 if j>0 and txt[j-1] in '¡¿' else j; shown=txt[b:e]; pos=e
        words.append([shown,s+o,s+o+d,k])
        if w.upper() in G: cues.append([s+o-.12,G[w.upper()]])
        if who!='t': continue
        v=[VIS.get(c,'') for c in w.lower() if c.isalpha()]; v=[x for x in v if x] or ['E']
        for q in range(int(round((s+o)*F)),min(n,int(round((s+o+d)*F))+1)):
            j=int((q/F-s)*SR); seg=a[max(0,j-500):j+800]; rms=np.sqrt(np.mean(seg**2)+1e-12) if len(seg) else 0
            x=v[min(len(v)-1,int(max(0,q/F-s-o)/max(d,.01)*len(v)))]
            op=float(np.clip((rms/ref-.05)*2.2,0,1))
            mouth[q]=[x,0 if x=='M' else round(max(.18 if op>.02 else 0,op),2)]
    cues.append([s+len(a)/SR+.1,'rest'])
cues.sort()
rs=np.random.RandomState(4); mix=np.zeros(M+SR)
def add(t,x,g):
    i=int(max(0,t)*SR); x=x[:max(0,len(mix)-i)]; mix[i:i+len(x)]+=x*g
def tt(d): return np.arange(int(d*SR))/SR
def kick(): u=tt(.3); return np.sin(2*np.pi*(45*u+90*(1-np.exp(-u*30))/30))*np.exp(-u*12)
def hat(): u=tt(.05); return np.diff(rs.randn(len(u)+1))*np.exp(-u*80)
def whoosh(d=.35): m=int(d*SR); return np.convolve(rs.randn(m),np.ones(18)/18,'same')*(np.arange(m)/m)**2
def impact(): u=tt(.9); return np.sin(2*np.pi*(38*u+60*(1-np.exp(-u*18))/18))*np.exp(-u*4)+rs.randn(len(u))*np.exp(-u*30)*.4
def pling(f): u=tt(.8); return np.sin(2*np.pi*f*u)*np.exp(-u*6)
beat=60/104; b=0; t=0
CH=[(262,330,392),(220,262,330),(175,220,262),(196,247,294)]
while t<END-1:
    add(t,kick(),.13); add(t+beat/2,hat(),.05)
    add(t,pling(CH[(b//4)%4][b%3]*2),.035); add(t+beat/2,pling(CH[(b//4)%4][(b+1)%3]*2),.025)
    t+=beat; b+=1
for i in range(1,N):
    if S[i][2]!=S[i-1][2]: add(starts[i]-.45,whoosh(),.45); add(starts[i]-.1,impact(),.28)
    elif S[i][2]=='shop': add(starts[i],pling(1319),.12)
for c0 in cues:
    if c0[1]!='rest': add(c0[0]+.08,impact(),.11); add(c0[0]-.2,whoosh(.25),.2)
add(0,impact(),.45)

# ---- banda sonora dramatica ----
def seg(sc,pa=0): return next((starts[i],starts[i]+len(A[i])/SR) for i,x in enumerate(S) if x[2]==sc and x[3]==pa)
def wt(sc,w,pa=0):
    k=next(i for i,x in enumerate(S) if x[2]==sc and x[3]==pa)
    return next((q[1] for q in words if q[3]==k and q[0].strip('¡¿.,:;!?').lower()==w),starts[k])
def strings(d,notes,att=1.2,rel=1.0,trem=0):
    u=tt(d); x=np.zeros_like(u)
    for f in notes:
        for det in (-.004,0,.0045):
            ph=2*np.pi*f*(1+det)*u+.012*np.sin(2*np.pi*5.2*u)*f/40
            for h in range(1,7): x+=np.sin(h*ph)/h**1.5
    env=np.clip(u/att,0,1)*np.clip((d-u)/rel,0,1)
    if trem: env*=.65+.35*np.sin(2*np.pi*trem*u)
    return x*env/(3*len(notes))
def heart(): u=tt(.22); return np.sin(2*np.pi*52*u)*np.exp(-u*18)
def riser(d): u=tt(d); n=np.convolve(rs.randn(len(u)),np.ones(6)/6,'same'); return (n*.6+np.sin(2*np.pi*(90*u+260*u*u/d))*.4)*(u/d)**3
def boomx(): u=tt(2.2); return np.sin(2*np.pi*(34*u+50*(1-np.exp(-u*9))/9))*np.exp(-u*1.8)+np.convolve(rs.randn(len(u)),np.ones(60)/60,'same')*np.exp(-u*5)*3
score=np.zeros(M+SR)
def put(t,x,g):
    i=int(max(0,t)*SR); x=x[:max(0,len(score)-i)]; score[i:i+len(x)]+=x*g
def hit(t,g=1): put(t-1.6,riser(1.6),.22*g); put(t,boomx(),.45*g)
def pulse(a,b,bpm,g):
    t=a
    while t<b: put(t,heart(),g); put(t+.19,heart(),g*.65); t+=60/bpm
# 1) el hambre: drone menor, latidos que se aceleran
a,b=seg('hunger'); put(a,strings(b-a+1.5,(73.4,110,146.8,174.6),2.0,1.2),.30); pulse(wt('hunger','corazón'),wt('hunger','único'),64,.5); pulse(wt('hunger','único'),b+1,92,.55)
hit(wt('hunger','corazón'),.8); hit(wt('hunger','único')-.15)
# 2) la duda: tremolo tenso
a,b=seg('doubt'); put(a,strings(b-a+.6,(82.4,123.5,155.6,185),.8,.5,7),.24); pulse(a,b,84,.35); hit(wt('doubt','poco'))
# 3) el total: revelacion
a,b=seg('total'); hit(wt('total','total')); put(a+.3,strings(b-a+.8,(130.8,196,261.6,329.6),.8,1.2),.24)
# 4) las 10 personas comen: crescendo mayor
a=seg('serve',0)[0]; b=seg('serve',2)[1]; d=b-a+1
ch=[(130.8,196,261.6,329.6),(146.8,220,293.7,370),(164.8,246.9,329.6,392),(174.6,261.6,349.2,440)]
for k,c in enumerate(ch): put(a+k*d/4,strings(d/4+1,c,1.0,1.0),.20+.05*k)
for k in range(10): put(a+.8+k*.4,pling((523,587,659,784,880)[k%5]*(1+k//5)),.13)
hit(a+.8,.7); hit(wt('serve','diez',2))
# 5) lo que no se puede y el manana
a=seg('cannot',0)[0]; b=seg('doubt',1)[1]; put(a,strings(b-a+.8,(69.3,103.8,138.6,164.8),1.5,1.0),.26); pulse(seg('doubt',1)[0],b,70,.45)
for w in ('alquiler','operación','hambre'): put(wt('cannot',w,3),boomx(),.3)
# 6) los amigos y el final: epico
a=seg('friends',0)[0]; b=seg('friends',1)[1]; put(a,strings(b-a+1,(146.8,220,293.7,370),2.0,1.0),.30); hit(wt('friends','cien'))
a=seg('doubt',2)[0]; put(a,strings(END-a,(110,164.8,220,261.6),1.5,.6,5),.22); pulse(a,seg('end')[0],100,.4); hit(wt('intro','ya',1)); hit(seg('end')[0]+.1)
put(seg('end')[0],strings(END-seg('end')[0],(130.8,196,261.6,329.6,523.2),.4,.8),.30)
env=np.convolve(np.abs(voice),np.ones(4000)/4000,'same'); duck=np.clip(env[:M]*14,0,1); mix=mix[:M]*(1-.55*duck)+score[:M]*(1-.4*duck)+voice[:M]*1.1
with wave.open('mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.tanh(mix)*31000).astype(np.int16).tobytes())
P=dict(K=[s[2] for s in S],N=[s[3] for s in S],W=[s[0] for s in S],S=starts,END=END,mouth=mouth,cues=cues,words=words)
open('index.html','w').write('<meta charset=utf-8><body style="margin:0"><canvas id=c width=1920 height=1080></canvas><script src=film.js></script>')
json.dump(dict(P=P,n=n),open('P.json','w')); print('dur',round(END,1))
