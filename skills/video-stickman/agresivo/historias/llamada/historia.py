"""La llamada (horizontal, 2:50)."""
import numpy as np
ANCHO,ALTO,BPM=1920,1080,112
# toma, parte del guion, palabra que la dispara, numero de aparicion, transicion, calma
TOMAS=[('suena',0,None,1,'corte',0),('miras',0,'miras',1,'latigo',0),('cable',0,'el',1,'zoom',0),('sigue',0,'y',1,'glitch',0),('contesta',0,'contestas',1,'latigo',0),('llora',0,'al',1,'barras',0),('nosola',0,'no',1,'zoom',0),('cuelga',0,'y',2,'latigoV',0),('quieto',0,'te',1,'corte',1),('tuya',0,'esa',1,'glitch',0),
('monedas',1,None,1,'iris',0),('nota',1,'y',1,'latigo',0),('ayer',1,'este',1,'giro',0),('una',1,'una',2,'barras',0),
('nocree',2,None,1,'latigo',0),('cafe',2,'hasta',1,'iris',0),('mete1',2,'metes',1,'zoom',0),('marca',2,'y',1,'latigo',0),('nocafe',2,'mañana',1,'barras',0),('baja',2,'cuelgas',1,'latigoV',0),('mancha',2,'la',3,'glitch',0),('bolsillo',2,'y',2,'zoom',0),
('grande',3,None,1,'latigo',0),('perdiste',3,'esa',1,'latigo',0),('domino',3,'y',1,'barras',0),('ano',3,'el',3,'iris',0),('mete2',3,'metes',1,'zoom',0),
('quien',4,None,1,'glitch',0),('soytu',4,'soy',1,'corte',0),('aja',4,'ajá',1,'zoom',0),('cuelga2',4,'y',1,'latigoV',0),('timismo',4,'te',1,'giro',0),('vuelve',4,'por',1,'latigoV',0),('gritas',4,'marcas',1,'latigo',0),('alarma',4,'pon',1,'glitch',0),('silencio',4,'silencio',1,'corte',1),('credencial',4,'abres',1,'iris',0),('tuyo',4,'el',1,'barras',0),
('queda',5,None,1,'zoom',0),('rosa',5,'al',1,'latigo',1),('regala',5,'cada',1,'barras',1),('nunca',5,'aunque',1,'latigo',1),('unico',5,'eres',1,'iris',1),('recoge',5,'luego',1,'latigo',1),('toca',5,'para',2,'zoom',1),
('hiela',6,None,1,'glitch',0),('oido',6,'ya',1,'iris',0),('sonaba',6,'sonaba',1,'glitch',0),('nosola2',6,'no',1,'zoom',0),('erarosa',6,'hablaba',1,'corte',0),
('reloj',7,None,1,'giro',0),('cruza',7,'rosa',1,'latigo',0),('camion',7,'en',1,'glitch',0),('corres',7,'corres',1,'latigo',0),('nombre',7,'gritas',1,'zoom',0),('nooye',7,'ella',1,'corte',1),('golpe',7,'un',3,'corte',1),('nada',7,'y',1,'corte',1),('rodando',7,'solo',1,'corte',1),
('vuelves',8,None,1,'iris',1),('mete3',8,'metes',1,'zoom',1),('contesta3',8,'contesta',1,'barras',1),('vas',8,'vas',1,'zoom',1),('detienes',8,'pero',1,'corte',1),('dijiste',8,'eso',1,'giro',0),('respira',8,'así',1,'iris',1),('flores',8,'mañana',1,'barras',0),('rebobina',8,'cuelgas',1,'glitch',0),('camion2',8,'el',1,'latigo',0),('vacia',8,'cruza',1,'latigo',0),('salva',8,'y',3,'iris',1),
('suena2',9,None,1,'zoom',0),('cable2',9,'el',2,'zoom',0),('contesta2',9,'contestas',1,'latigo',0),('nollora',9,'es',1,'barras',1),('gracias',9,'solo',1,'iris',1),('cae',9,'y',1,'latigoV',0),('podrias',9,'podrías',1,'zoom',1),('dejas',9,'pero',2,'latigo',1),('quienvenga',9,'para',1,'barras',1),('entiendes',9,'ahora',1,'iris',1),('final',9,'y',2,'zoom',0)]
GOLPES=[(0,'suena',1,0),(0,'cortado',1,0),(0,'sonando',1,0),(0,'sola',1,0),(0,'cuelga',1,.08),(0,'tuya',1,0),(1,'tres',1,0),(1,'ayer',1,0),(1,'moneda',1,0),(1,'llamada',1,0),(2,'crees',1,0),(2,'día',1,0),(2,'encima',1,0),(2,'moneda',1,0),(2,'café',2,0),(2,'está',1,0),(2,'dinero',1,0),
(3,'grande',1,0),(3,'perdiste',1,0),(3,'autobús',2,.3),(3,'entrevista',1,.3),(3,'entrevista',2,.65),(3,'año',1,0),(3,'moneda',1,0),(4,'tú',1,0),(4,'cuelgas',1,.08),(4,'colgar',1,0),(4,'mismo',1,0),(4,'caer',1,0),(4,'gritas',1,0),(4,'pon',1,0),(4,'alarma',1,0),(4,'credencial',1,0),(4,'tuyo',1,0),
(5,'una',1,0),(6,'hiela',1,0),(6,'detrás',1,0),(6,'sola',1,0),(6,'rosa',1,0),(7,'falta',1,0),(7,'minuto',1,0),(7,'camión',1,0),(7,'frenos',1,0),(7,'corres',1,0),(7,'gritas',1,0),(8,'sirvió',1,0),(8,'todas',1,0),(8,'camión',1,0),(8,'vacía',1,0),(9,'suena',1,0),(9,'cortado',1,0),(9,'moneda',1,0),(9,'qué',1,0)]
SR=48000
def filtro(x,lo,hi):
    f=np.fft.rfft(x); k=np.fft.rfftfreq(len(x),1/SR); f[(k<lo)|(k>hi)]=0; return np.fft.irfft(f,len(x))
def voz(v,T,pal):
    """La voz que llega por el auricular suena a telefono."""
    v=v.copy()
    for p,a,na,b,nb in((0,'no',1,'sola',1),(4,'soy',1,'mañana',1),(6,'no',1,'sola',1),(9,'gracias',1,'gracias',1)):
        i,j=int((T(p,a,na)-.03)*SR),int((pal(p,b,nb)[1]+.06)*SR); s=v[i:j]; r=np.sqrt((s**2).mean()); q=np.tanh(filtro(s,380,3300)/(r+1e-9)*.9); q*=1.05*r/np.sqrt((q**2).mean()); w=np.minimum(1,np.minimum(np.arange(len(s)),len(s)-np.arange(len(s)))/(.02*SR)); v[i:j]=s*(1-w)+q*w
    return v
def sonido(H,S):
    globals().update(H); globals().update(S)
    def ring(d): u=tt(d); return (np.sin(2*np.pi*1180*u)+.8*np.sin(2*np.pi*1490*u)+.4*np.sin(2*np.pi*2960*u))*(.55+.45*np.sign(np.sin(2*np.pi*21*u)))*np.minimum(1,u*60)*np.minimum(1,(d-u)*9)/2
    def clink(): return pling(2637,.9)+.8*pling(3951,.9)
    def camp(g=1.): u=tt(2.6); return g*sum(a*np.sin(2*np.pi*1568*m*u)*np.exp(-u*k) for m,a,k in((1,.6,1.6),(2.01,.35,2.4),(2.76,.3,3.2),(5.4,.12,6)))
    def tono(a,b,d): u=tt(d); return (np.sin(2*np.pi*a*u)+np.sin(2*np.pi*b*u))*.5*np.minimum(1,u*90)*np.minimum(1,(d-u)*60)
    def clic_(): u=tt(.16); return ruido(.16,250,3500)*np.exp(-u*45)+np.sin(2*np.pi*140*u)*np.exp(-u*30)
    def bocina(d): u=tt(d); return sum(np.sign(np.sin(2*np.pi*f*u))*.3+np.sin(2*np.pi*f*u)*.5 for f in(277,349))*np.minimum(1,u*14)*np.minimum(1,(d-u)*8)*.5
    A=dict(Am=(110,220,261.6,329.6),F=(87.3,174.6,220,261.6),C=(130.8,196,261.6,329.6),G=(98,196,246.9,293.7),Em=(82.4,164.8,196,246.9),Dm=(73.4,146.8,220,293.7))
    tg=T(7,'golpe')-.04
    quieto=[(X['quieto'],X['tuya']),(X['silencio'],X['credencial']),(X['rosa'],X['hiela']),(tg,X['dijiste']),(X['respira'],X['flores']),(X['salva'],X['suena2']),(X['nollora'],X['cae']),(X['podrias'],T(9,'qué'))]
    b=60/BPM; k=0; t=0; pro=['Am','F','C','G']
    while t<END-1:
        ac=A[pro[(k//8)%4]]
        if not any(a<=t<z for a,z in quieto):
            pon(mu,t,kick(),.55); pon(mu,t+b/2,hat(),.16); pon(mu,t+b/4,hat(),.07); pon(mu,t+.75*b,hat(),.07)
            if k%2: pon(mu,t,snare(),.26)
            if X['reloj']<=t<tg: pon(mu,t+b/2,kick(),.4)
            for z in(0,.5): pon(mu,t+z*b,bajo(ac[0]/2 if ac[0]>90 else ac[0],b*.46),.17)
            for z in range(4): pon(mu,t+z*b/4,pling(ac[1+(k+z)%3]*2,.5),.055)
        t+=b; k+=1
    for a,z,ac,g,tr in((0,X['llora'],'Am',.18,7),(X['llora'],X['monedas'],'Dm',.3,0),(X['monedas'],X['nocree'],'C',.16,0),(X['nocree'],X['grande'],'F',.12,0),(X['grande'],X['quien'],'Am',.16,0),(X['quien'],X['silencio'],'C',.1,0),(X['silencio'],X['credencial'],'Em',.14,5),(X['credencial'],X['queda'],'C',.24,0),(X['queda'],X['rosa'],'Em',.22,0),(X['rosa'],X['unico'],'F',.3,0),(X['unico'],X['recoge'],'C',.32,0),(X['recoge'],X['hiela'],'F',.28,0),(X['hiela'],X['sonaba'],'Em',.3,7),(X['sonaba'],X['reloj'],'Dm',.32,0),(X['reloj'],X['camion'],'Am',.28,7),(X['camion'],tg,'Em',.34,9),
        (X['rodando'],X['vuelves'],'Am',.2,0),(X['vuelves'],X['contesta3'],'Am',.36,0),(X['contesta3'],X['detienes'],'F',.34,0),(X['detienes'],X['respira'],'Em',.3,0),(X['respira'],X['flores'],'F',.36,0),(X['flores'],X['camion2'],'C',.34,0),(X['camion2'],X['salva'],'Em',.28,9),(X['salva'],X['suena2'],'C',.42,0),(X['suena2'],X['nollora'],'Am',.18,0),(X['nollora'],X['cae'],'F',.36,0),(X['cae'],X['dejas'],'G',.28,0),(X['dejas'],X['entiendes'],'C',.34,0),(X['entiendes'],X['final'],'F',.36,0),(X['final'],END,'C',.34,0)):
        pon(mu,a,cuerdas(z-a+.4,A[ac],.3,.5,tr),g)
    for s in tomas[1:]:
        if tg-.1<s['t']<X['vuelves']-.1: continue
        if s['tr']!='corte': pon(fx,s['t']-.24,whoosh(),.26 if not s['calma'] else .13)
        if not s['calma']: pon(fx,s['t'],impacto(),.2)
    for q in golpes: pon(fx,q,impacto(),.3); pon(fx,q-.2,whoosh(.24),.14)
    # telefono
    for a,z in((T(0,'suena')-.1,1.5),(X['sigue'],1.15),(T(9,'suena')-.1,1.3),(T(9,'venga'),.9),(T(9,'dirías')+1.1,1.0)): pon(fx,a,ring(z),.24)
    for q in(T(0,'cortado'),T(9,'cortado')):
        for j in range(5): pon(fx,q+j*.13,ruido(.09,2500,11000)*np.exp(-tt(.09)*30),.22)
    for q in(T(0,'cuelga')+.08,T(2,'cuelgas'),T(4,'cuelgas')+.08,T(8,'cuelgas')): pon(fx,q,clic_(),.6)
    for q in(X['contesta'],X['contesta2'],X['contesta3']): pon(fx,q+.1,clic_(),.35)
    for q in range(3): pon(fx,T(0,'cuelga')+.35+q*.42,tono(425,425,.2),.12)
    for q in range(4): pon(fx,T(4,'colgar')+q*.36,tono(425,425,.18),.16)
    for i,(p,w) in enumerate(((2,'moneda'),(3,'moneda'),(8,'moneda'),(4,'caer'),(9,'moneda'))): pon(fx,T(p,w),clink(),.3); pon(fx,T(p,w)+.13,clink(),.14)
    for i in range(3): pon(fx,T(1,'tres')+i*.2-.05,clink(),.26)
    D=dict(zip('5012',((770,1336),(941,1336),(697,1209),(697,1336)))); D['3']=(697,1477); d=fin('marca')-X['marca']
    for i,c in enumerate('5550123'): pon(fx,X['marca']+i*(d-.25)/7,tono(*D[c],.12),.2)
    # objetos
    pon(fx,T(2,'encima'),splash(),.5); pon(fx,T(2,'ya'),whoosh(.7)[::-1],.3); pon(fx,T(2,'está'),pling(1319),.2)
    pon(fx,X['perdiste'],motor(2.2),.24)
    for w,k_,o in(('autobús',2,.36),('entrevista',1,.36),('entrevista',2,.71)): pon(fx,T(3,w,k_)+o,impacto(),.45)
    a=T(4,'alarma'); u=tt(1.0); pon(fx,a-.3,np.sign(np.sin(2*np.pi*930*u))*(np.sin(2*np.pi*9*u)>0)*.5*np.minimum(1,(1-u)*8),.2)
    for q,f in enumerate((784,1047,1319,1568)): pon(fx,T(4,'credencial')+q*.06,pling(f,1.8),.18)
    for q,f in enumerate((523,659,784,1047)): pon(fx,T(4,'tuyo')+q*.05,pling(f,1.8),.2)
    for q in range(5): pon(fx,T(5,'cada')+q*.2,pop(),.2)
    for q in(T(5,'toca'),T(5,'toca')+.48,T(5,'campanita')+.2): pon(fx,q,camp(),.34)
    pon(fx,T(0,'llora'),camp(.5),.12); pon(fx,T(0,'llora')+.5,camp(.5),.1)   # pista: la campanita ya sonaba en la primera llamada
    for q in(T(6,'campanita'),T(6,'detrás'),T(6,'detrás')+.5): pon(fx,q,camp(),.3)
    pon(fx,X['hiela'],ruido(1.2,5000,14000)*np.exp(-tt(1.2)*3),.14)
    q=X['reloj']
    while q<tg: pon(fx,q,ruido(.05,1500,5000)*np.exp(-tt(.05)*90),.4); q+=.5 if q<X['camion'] else .25
    pon(fx,X['camion'],motor(fin('camion')-X['camion']+.1),.4); pon(fx,T(7,'frenos'),ruido(.9,1800,6000)*(.6+.4*np.sign(np.sin(tt(.9)*2*np.pi*70))),.24); pon(fx,X['nooye']+.1,bocina(tg-X['nooye']-.1),.34)
    q=X['corres']
    while q<tg: pon(fx,q,latido(),.7); pon(fx,q+.15,latido(),.45); q+=.45
    pon(fx,tg-1.1,riser(1.1),.3); pon(fx,tg,impacto(),1.1); pon(fx,tg,ruido(.5,80,1800)*np.exp(-tt(.5)*9),.5)
    mu[int((tg+.02)*SR):int((X['rodando']-.1)*SR)]=0; i=int((tg+1.0)*SR); j=int((X['rodando']-.1)*SR); fx[i:j]*=np.linspace(1,0,j-i)**2
    for q,g in((.05,.4),(.55,.3),(.95,.24),(1.3,.18),(1.6,.12)): pon(fx,X['rodando']+q,camp(),g)
    d=X['respira']+1-X['vuelves']; ll=ruido(d,900,8000); w=tt(d)[:len(ll)]; pon(fx,X['vuelves']-.1,ll*np.minimum(1,w*2)*np.minimum(1,(d-w)/1.5),.055)
    for q,f in enumerate((523,659,784,1047,1319,1568)): pon(fx,T(8,'todas')+q*.06,pling(f,2),.17)
    pon(fx,X['rebobina'],whoosh(.9)[::-1],.4); pon(fx,X['camion2'],motor(fin('vacia')-X['camion2']),.36); pon(fx,X['vacia'],bocina(.9),.2)
    for q in range(8): pon(fx,T(8,'contando')-.2+q*.14,pling(1568+110*(q%5),.5),.08)
    for f in(784,1047,1319,1568): pon(fx,T(9,'gracias'),pling(f,2.6),.17)
    for f in(523,784,1047,1319): pon(fx,T(9,'dirías'),pling(f,2.6),.16)
