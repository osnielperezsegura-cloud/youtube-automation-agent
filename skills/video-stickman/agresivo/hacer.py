"""Version agresiva vertical. Uso: python3 hacer.py CARPETA datos|test SEG...|full
CARPETA: carpeta de trabajo con voz.f32 y tiempos.json (ver ../animacion/voz.py y tiempos.py)."""
import sys,os,json,re,wave,base64,subprocess,numpy as np
from concurrent.futures import ProcessPoolExecutor
AQUI=os.path.dirname(os.path.abspath(__file__)); D=os.path.abspath(sys.argv[1]); F,SR,BPM=30,48000,112
# toma, parte del guion, palabra que la dispara, numero de aparicion, transicion, calma
TOMAS=[('pisa',0,None,1,'corte',0),('agujero',0,'el',1,'zoom',0),('billete',0,'y',1,'latigoV',0),
('tom',1,None,1,'glitch',0),('dinero',1,'es',1,'zoom',0),('una',1,'alcanza',1,'giro',0),
('vista',2,None,1,'latigoV',0),('vitrina',2,'en',1,'iris',0),('oferta',2,'oferta',1,'glitch',0),('hoy',2,'solo',1,'giro',0),
('corre',3,None,1,'latigo',0),('frena',3,'pero',1,'corte',0),('busca',3,'busca',1,'barras',0),('letrero',3,'su',1,'zoom',0),
('otro',4,None,1,'iris',0),('pasos',4,'das',1,'latigo',0),('juez',4,'hasta',1,'glitch',0),
('sienta',5,None,1,'barras',1),('cumple',5,'hoy',1,'iris',0),('ultimo',5,'y',1,'latigo',0),('tenia',5,'tenía',1,'zoom',1),('perdi',5,'lo',1,'glitch',1),
('mira',6,None,1,'latigoV',0),('dibujo',6,'en',1,'corte',0),('sucartel',6,'miras',2,'latigo',0),('misma',6,'la',1,'zoom',0),
('hora',7,None,1,'glitch',0),('doble',7,'el',1,'barras',0),
('aprieta',8,None,1,'zoom',0),('rojas',8,'miras',1,'latigo',0),('julio',8,'miras',2,'latigo',0),('abre',8,'y',1,'corte',1),('suyo',8,'creo',1,'iris',1),('persiana',8,'la',2,'glitch',0),('sube',8,'julio',2,'barras',0),
('llueve',9,None,1,'iris',1),('mismo',9,'pisas',1,'latigoV',0),('agujero2',9,'el',2,'zoom',0),('ventana',9,'pero',1,'barras',1),('sonrie',9,'y',1,'zoom',1),('final',9,'FIN',1,'glitch',0)]
GOLPES=[(0,'charco',1,-.05),(0,'agujero',1,0),(0,'veinte',1,0),(1,'tom',1,0),(1,'todo',1,0),(1,'sola',1,0),(2,'meses',1,0),(2,'veinte',1,0),(2,'seis',1,0),(3,'puerta',1,0),(3,'anciano',1,0),(3,'descalzo',1,0),(3,'ayuda',1,0),
(4,'más',1,0),(4,'chof',1,0),(4,'chof',2,0),(4,'juzgando',1,.06),(5,'julio',1,0),(5,'cumple',1,0),(5,'autobús',1,0),(5,'seis',1,0),(5,'perdí',1,0),(6,'dibujada',1,0),(6,'misma',1,0),(7,'ocho',1,0),(7,'enciende',1,0),(8,'cierra',1,.1),(8,'sube',1,0),(9,'charco',1,-.05),(9,'agujero',1,0)]
J=json.load(open(D+'/tiempos.json')); P=J['partes']; END=J['total']; n=int(END*F); M=int(END*SR)
lim=lambda s:re.sub(r'[^a-záéíóúñü0-9]','',s.lower())
def pal(p,w,k=1): return [q for q in P[p]['pal'] if lim(q[2])==w][k-1]
def T(p,w,k=1): return pal(p,w,k)[0]
tomas=[]
for id,p,w,k,tr,ca in TOMAS:
    t=0 if not tomas else P[9]['pal'][-1][1]+.45 if w=='FIN' else P[p]['ini']-.1 if w is None else T(p,w,k)-.1
    tomas.append(dict(id=id,t=round(t,3),tr=tr,calma=ca))
assert all(a['t']<b['t'] for a,b in zip(tomas,tomas[1:])),'tomas fuera de orden'
golpes=[round(T(p,w,k)+o,3) for p,w,k,o in GOLPES]
def datos():
    v=np.fromfile(D+'/voz.f32',np.float32).astype(float)[:M]; v=np.pad(v,(0,M-len(v))); VIS=dict(zip('aáeéiíyoóuúü','AAEEEEEOOUUU')); mouth=[['M',0] for _ in range(n)]
    for p in P:
        i0,i1=int(p['ini']*SR),int(p['fin']*SR); ref=np.percentile(np.abs(v[i0:i1]),95)
        for a,z,w in p['pal']:
            L=[VIS.get(c,'M' if c in 'mbpfv' else '') for c in lim(w)]; L=[x for x in L if x] or ['E']
            for q in range(round(a*F),min(n,round(z*F)+1)):
                j=int(q/F*SR); rms=np.sqrt(np.mean(v[max(0,j-600):j+900]**2)+1e-12); op=float(np.clip((rms/ref-.05)*2.2,0,1)); x=L[min(len(L)-1,int(max(0,q/F-a)/max(z-a,.01)*len(L)))]; mouth[q]=[x,0 if x=='M' else round(max(.18 if op>.02 else 0,op),2)]
    words=[[w,a,z,i] for i,p in enumerate(P) for a,z,w in p['pal']]
    json.dump(dict(tomas=tomas,golpes=golpes,mouth=mouth,words=words,END=END,bpm=BPM),open(D+'/P.json','w'),ensure_ascii=False); sonido(v)
    tom=subprocess.run(['node',AQUI+'/../../../personajes/tom/pose.js','fuente'],capture_output=True,text=True,check=True).stdout
    h=lambda f:open(AQUI+'/'+f).read()
    # arte.js define g y T; tom.js oficial va despues y todo se ejecuta como un solo guion
    a=h('arte.js'); k=a.index('\n',a.index('var g=')); open(D+'/film.js','w').write(a[:k+1]+tom+'\n'+a[k+1:]+h('motor.js')+h('tomas.js'))
    open(D+'/index.html','w').write('<meta charset=utf-8><body style="margin:0"><canvas id=c width=1080 height=1920></canvas><script src=film.js></script>')
    print('duracion',round(END,1),'tomas',len(tomas),'golpes',len(golpes))
def sonido(v):
    R=np.random.default_rng(4); fx=np.zeros(M+3*SR); mu=np.zeros(M+3*SR); tt=lambda d:np.arange(int(d*SR))/SR
    def pon(d,t,x,g=1):
        i=int(max(0,t)*SR); x=x[:max(0,len(d)-i)]; d[i:i+len(x)]+=x*g
    def ruido(d,lo,hi):
        m=int(d*SR); f=np.fft.rfft(R.normal(size=m)); k=np.fft.rfftfreq(m,1/SR); f[(k<lo)|(k>hi)]=0; x=np.fft.irfft(f,m); return x/np.abs(x).max()
    def kick(): u=tt(.32); return np.sin(2*np.pi*(46*u+110*(1-np.exp(-u*32))/32))*np.exp(-u*11)
    def snare(): u=tt(.2); return ruido(.2,900,9000)*np.exp(-u*22)+.5*np.sin(2*np.pi*190*u)*np.exp(-u*20)
    def hat(): u=tt(.05); return ruido(.05,7000,16000)*np.exp(-u*80)
    def bajo(f,d): u=tt(d); return np.tanh(3*np.sin(2*np.pi*f*u)+.6*np.sin(4*np.pi*f*u))*np.exp(-u*3)*np.clip(u*120,0,1)*np.clip((d-u)*60,0,1)
    def impacto(): u=tt(1.1); return np.sin(2*np.pi*(36*u+70*(1-np.exp(-u*16))/16))*np.exp(-u*4)+ruido(1.1,200,5000)*np.exp(-u*26)*.5
    def whoosh(d=.34): u=tt(d); return ruido(d,500,7000)*np.sin(np.pi*(u/d)**1.6)**2
    def riser(d): u=tt(d); return (ruido(d,800,9000)*.5+np.sin(2*np.pi*(110*u+320*u*u/d))*.35)*(u/d)**2.5
    def pling(f,d=1.3): u=tt(d); return sum(a*np.sin(2*np.pi*f*m*u)*np.exp(-u*(3.5+m)) for m,a in((1,.6),(2,.25),(3.01,.12)))
    def pop(): u=tt(.12); return np.sin(2*np.pi*(400*u+2800*u*u))*np.exp(-u*28)
    def splash(): u=tt(.9); return ruido(.9,400,7000)*np.exp(-u*5.5)*np.minimum(1,u*90)+.6*np.sin(2*np.pi*(190*u-70*u*u))*np.exp(-u*11)
    def chof(): u=tt(.4); f=230+380*np.sin(np.pi*u/.4)**2; return (.8*np.sin(2*np.pi*np.cumsum(f)/SR)+.6*ruido(.4,300,3000))*np.sin(np.pi*u/.4)**.7
    def motor(d): u=tt(d); return (np.sign(np.sin(2*np.pi*(46+4*np.sin(u*9))*u))*.3+.6*np.sin(2*np.pi*58*u)+.25*ruido(d,60,400))*np.minimum(1,u*5)*np.minimum(1,(d-u)*4)
    def cuerdas(d,ns,at=.5,re=.6,tr=0):
        u=tt(d); x=np.zeros_like(u)
        for f in ns:
            for q in(-.004,0,.0045):
                for h in range(1,6): x+=np.sin(h*2*np.pi*f*(1+q)*u)/h**1.5
        e=np.clip(u/at,0,1)*np.clip((d-u)/re,0,1); return x*e*(1 if not tr else .6+.4*np.sin(2*np.pi*tr*u))/(3*len(ns))
    def latido(): u=tt(.24); return np.sin(2*np.pi*50*u)*np.exp(-u*16)
    X={s['id']:s['t'] for s in tomas}; ids=[s['id'] for s in tomas]; fin=lambda i:(tomas[ids.index(i)+1]['t'] if ids.index(i)+1<len(ids) else END)
    A=dict(Am=(110,220,261.6,329.6),F=(87.3,174.6,220,261.6),C=(130.8,196,261.6,329.6),G=(98,196,246.9,293.7),Em=(82.4,164.8,196,246.9))
    # bateria: fuerte en accion, ausente en lo emotivo
    quieto=[(X['sienta'],X['cumple']),(X['tenia'],X['hora']),(X['abre'],X['persiana']),(X['llueve'],X['mismo']),(X['ventana'],T(9,'sonríes'))]
    b=60/BPM; k=0; t=0; pro=['Am','F','C','G']
    while t<END-1:
        ac=A[pro[(k//8)%4]]; q=any(a<=t<z for a,z in quieto)
        if not q:
            pon(mu,t,kick(),.55); pon(mu,t+b/2,hat(),.16); pon(mu,t+b/4,hat(),.07); pon(mu,t+.75*b,hat(),.07)
            if k%2: pon(mu,t,snare(),.26)
            for z in(0,.5): pon(mu,t+z*b,bajo(ac[0]/2 if ac[0]>90 else ac[0],b*.46),.17)
            for z in range(4): pon(mu,t+z*b/4,pling(ac[1+(k+z)%3]*2,.5),.055)
        t+=b; k+=1
    for a,z,ac,g in((0,X['vista'],'Am',.13),(X['vista'],X['frena'],'C',.12),(X['frena'],X['otro'],'Am',.2),(X['otro'],X['sienta'],'F',.1),(X['sienta'],X['cumple'],'F',.22),(X['cumple'],X['tenia'],'C',.18),(X['tenia'],X['mira'],'Am',.28),(X['mira'],X['misma'],'Em',.24),(X['misma'],X['hora'],'C',.26),(X['hora'],X['abre'],'Em',.2),(X['suyo'],X['persiana'],'F',.32),(X['persiana'],X['llueve'],'G',.2),(X['llueve'],X['ventana'],'Am',.26),(X['ventana'],X['sonrie'],'F',.32),(X['sonrie'],END,'C',.34)):
        pon(mu,a,cuerdas(z-a+.5,A[ac],.35,.6,7 if ac=='Em' else 0),g)
    for s in tomas[1:]:
        if s['tr']!='corte' or s['id']=='frena': pon(fx,s['t']-.24,whoosh(),.26 if not s['calma'] else .15)
        if not s['calma']: pon(fx,s['t'],impacto(),.2)
    for q in golpes: pon(fx,q,impacto(),.3); pon(fx,q-.2,whoosh(.24),.14)
    for p in(0,9): pon(fx,T(p,'charco')-.05,splash(),.6); pon(fx,T(p,'entra'),ruido(1.3,300,2500)*np.sin(np.arange(int(1.3*SR))/SR*40)**2*np.hanning(int(1.3*SR)),.16)
    for q in(1,2): pon(fx,T(4,'chof',q),chof(),.65); pon(fx,T(4,'chof',q),splash(),.25)
    for f in(1047,1319,1568): pon(fx,T(0,'veinte')+(f-1047)/5000,pling(f),.2)
    pon(fx,X['oferta']+.02,pling(1319),.24); pon(fx,T(2,'veinte')+.04,pling(1760),.24)
    for q in range(8): pon(fx,T(2,'meses')-.25+q*.12,pop(),.16)
    u=X['hoy']; h=0
    while u<T(2,'seis'): pon(fx,u,ruido(.03,1800,5000)*np.exp(-tt(.03)*110),.35); u+=max(.045,.13-.01*h); h+=1
    pon(fx,X['frena']-.02,ruido(.38,900,4200)*np.exp(-tt(.38)*6)*(.6+.4*np.sign(np.sin(tt(.38)*2*np.pi*95))),.34)
    pon(fx,T(4,'juzgando')+.06,ruido(.25,150,2500)*np.exp(-tt(.25)*24)+np.sin(2*np.pi*180*tt(.25))*np.exp(-tt(.25)*22),.55)
    for q,f in enumerate((523,659,784,1047,1319)): pon(fx,T(5,'cumple')+q*.08,pling(f),.2)
    for q in range(12): pon(fx,T(6,'estrella')+q*.09,pling(1568+110*(q%5),.5),.07)
    for f in(784,1175,1568): pon(fx,T(6,'misma'),pling(f,2),.24)
    pon(fx,T(6,'misma')-1.0,riser(1.0),.2)
    for q in range(4): pon(fx,X['hora']+q*.42,ruido(.05,1500,5000)*np.exp(-tt(.05)*90),.5)
    pon(fx,T(7,'bajar'),ruido(1.5,150,1800)*(.6+.4*np.sign(np.sin(tt(1.5)*2*np.pi*14))),.18); pon(fx,T(7,'enciende'),motor(X['aprieta']-T(7,'enciende')+.2),.26)
    u=X['aprieta']
    while u<X['abre']: pon(fx,u,latido(),.75); pon(fx,u+.17,latido(),.5); u+=1/1.7
    pon(fx,T(8,'mano')-.8,riser(.8),.22); [pon(fx,T(8,'mano')+q*.05,pling(f,2.2),.2) for q,f in enumerate((523,784,1047,1568))]
    pon(fx,T(8,'suyo'),pling(1319,2),.2); pon(fx,T(8,'cierra')+.1,impacto(),.6); pon(fx,T(8,'cierra')+.1,ruido(.5,200,4000)*np.exp(-tt(.5)*12),.35); pon(fx,X['sube'],motor(1.6),.2)
    d=T(9,'sonríes')-X['llueve']+1; ll=ruido(d,900,8000); w=tt(d)[:len(ll)]; pon(fx,X['llueve']-.1,ll*np.minimum(1,w*3)*np.minimum(1,(d-w)/1.2),.055)
    for q in range(8): pon(fx,T(9,'dibuja')+q*.12,pling(1319+160*(q%4),.5),.08)
    for f in(784,1047,1319,1568): pon(fx,T(9,'sonríes'),pling(f,2.4),.16)
    pon(fx,X['final'],impacto(),.5)
    v=v/np.abs(v).max(); e=np.convolve(np.abs(v),np.ones(SR//6)/(SR//6),'same'); duck=np.clip(e/.05,0,1); m=v*.95+fx[:M]*(1-.35*duck)*.62+mu[:M]*(1-.6*duck)*.42
    m*=np.minimum(1,(M-np.arange(M))/(.6*SR)); m=np.tanh(m*1.05); m*=.93/np.abs(m).max()
    with wave.open(D+'/bruto.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((m*32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/bruto.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000','-ac','2',D+'/audio.wav'],check=True)
def abre(p):
    x='/opt/pw-browsers/chromium'; br=p.chromium.launch(executable_path=x) if os.path.exists(x) else p.chromium.launch(); pg=br.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('file://'+D+'/index.html'); assert not errs,errs; pg.evaluate('P=>load(P)',json.load(open(D+'/P.json'))); return br,pg
def cuadro(pg,t): return base64.b64decode(pg.evaluate('t=>{draw(t);return c.toDataURL("image/jpeg",.93)}',t).split(',')[1])
def tramo(a):
    from playwright.sync_api import sync_playwright
    k,i0,i1=a
    with sync_playwright() as p:
        br,pg=abre(p); ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -r {F} -i - -c:v libx264 -preset veryfast -crf 19 -threads 1 -pix_fmt yuv420p {D}/a{k:02}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(i0,i1): ff.stdin.write(cuadro(pg,i/F))
        ff.stdin.close(); assert ff.wait()==0; br.close()
if __name__=='__main__':
    o=sys.argv[2]
    if o=='datos': datos()
    elif o=='test':
        from playwright.sync_api import sync_playwright
        import time
        with sync_playwright() as p:
            br,pg=abre(p); ts=[float(x) for x in sys.argv[3:]] or [s['t']+.72*((tomas[i+1]['t'] if i+1<len(tomas) else END)-s['t']) for i,s in enumerate(tomas)]; t0=time.time()
            for i,t in enumerate(ts): open(f'{D}/h{i:02}.jpg','wb').write(cuadro(pg,t))
            print(len(ts),'cuadros',round((time.time()-t0)/len(ts),3),'s c/u'); br.close()
        co=7; subprocess.run(f'ffmpeg -v error -y -i {D}/h%02d.jpg -frames:v 1 -vf scale=270:-2,tile={co}x{-(-len(ts)//co)} {D}/hoja.jpg'.split(),check=True); [os.remove(f'{D}/h{i:02}.jpg') for i in range(len(ts))]
    else:
        N=16
        with ProcessPoolExecutor(os.cpu_count()) as ex: list(ex.map(tramo,[(k,n*k//N,n*(k+1)//N) for k in range(N)]))
        open(D+'/lista.txt','w').write(''.join(f"file 'a{k:02}.mp4'\n" for k in range(N)))
        subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i {D}/lista.txt -i {D}/audio.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {D}/agresivo.mp4'.split(),check=True); print('LISTO')
