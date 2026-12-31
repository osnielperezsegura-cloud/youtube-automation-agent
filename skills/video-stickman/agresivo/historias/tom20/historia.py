"""Tom y los 20 dolares (vertical)."""
import numpy as np
ANCHO,ALTO,BPM=1080,1920,112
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
def sonido(H,S):
    globals().update(H); globals().update(S)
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
