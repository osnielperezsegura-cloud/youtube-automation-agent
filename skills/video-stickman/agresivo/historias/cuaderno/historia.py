"""El cuaderno (horizontal, unos 6 min)."""
import numpy as np
ANCHO,ALTO,BPM=1920,1080,112
# toma, parte del guion, palabra que la dispara, numero de aparicion, transicion, calma
_=lambda s:[(a[0],p,None if a[1]=='-' else a[1],int(a[2]),a[3],int(a[4])) for p,l in enumerate(s.strip().split('\n')) for a in (x.split(',') for x in l.split())]
TOMAS=_("""cae,-,1,corte,0 nombre,con,1,latigo,0 pag1,la,1,giro,0 dice,y,1,zoom,0 entere,que,2,glitch,0 letra,conoces,1,latigo,0 abuelo0,es,2,iris,0
puerta1,-,1,latigo,0 traje,tu,1,barras,0 nunca,él,1,zoom,0 fechas,vuelves,1,giro,0 juegos,y,2,latigoV,0
seis,-,1,iris,0 cajon2,tu,1,latigo,0 cuento,y,1,latigo,0 pierde,si,1,zoom,0 todas,la,1,glitch,0 ramona,todas,2,barras,0 mes,pero,1,iris,0 creias,tú,2,latigo,0 nota2,debajo,1,latigoV,0
ocho,-,1,iris,0 deja,tenías,1,latigo,0 corre3,y,1,latigo,0 anselmo,era,1,barras,0 lento,un,2,glitch,0 abre3,don,2,zoom,0 miro3,miró,1,corte,1 mirati,te,1,corte,1 lloro,y,2,corte,1 nota3,debajo,1,iris,1
diez,-,1,iris,0 trato,una,1,zoom,0 david,david,1,barras,0 jonas,jonás,1,latigo,0 hijo,el,4,barras,0 llorab,porque,1,corte,1 cuarenta,ganaste,1,latigoV,0 barriga,y,3,glitch,0 nota4,debajo,1,latigoV,0
quince,-,1,glitch,0 rompe,un,2,latigo,0 furia,tú,1,zoom,0 refrescos,tu,1,latigo,0 tres5,tardaste,1,latigoV,0 otro,en,1,latigo,0 nota5,debajo,1,giro,0 listo,y,2,zoom,0
paraque,-,1,glitch,0 espia,espía,1,barras,0 astro,astronauta,1,latigoV,0 entrena,entrenador,1,latigo,0 pasa,pasas,1,latigo,0 falta,falta,1,zoom,0 siguiente,y,1,corte,0 evan,evangelista,1,glitch,0 evan2,evangelista,2,zoom,0 pizza,si,1,latigo,0
dir,-,1,latigoV,0 hoy,es,1,glitch,0 reloj7,miras,1,latigo,0 corre7,corres,1,latigo,0 esquina,doblas,1,latigo,0 secae,se,1,zoom,0 perro,un,1,latigo,0 negocia,negocias,1,corte,0 gana,el,4,iris,0 bocad,le,1,latigo,0 recupera,recuperas,1,zoom,0 siete52,siete,2,glitch,0
salonf,-,1,barras,0 abre8,abres,1,zoom,0 gente8,doscientas,1,iris,0 panad,reconoces,1,latigo,0 carte,al,1,latigo,0 anse8,y,1,latigo,0 esc8,tu,1,barras,0 mic,se,1,zoom,0 bocaa,abre,1,corte,0 sale,y,2,corte,1 intenta,lo,1,zoom,0 nada8,nada,2,corte,1 perdio,perdió,1,corte,1 teve,entonces,1,latigo,0 papel8,saca,1,latigo,0 toca,te,2,glitch,0
hiela,-,1,corte,0 caras,doscientas,1,zoom,0 levanta,levantas,1,latigoV,0 cosas,las,1,latigo,0 esto,todo,1,glitch,0 baja9,él,1,corte,1 decid,decidiste,1,glitch,0 nadie9,nadie,1,corte,1 vuelta,das,1,corte,1 vas9,y,1,corte,1
frio,-,1,corte,1 tres10,faltan,1,corte,1 casa10,podrías,1,latigo,1 pasos,entonces,1,corte,1 esel,es,1,corte,1 agarra,no,1,corte,1 mano,solo,1,corte,1 arranc,la,2,iris,1
une,-,1,corte,1 semilla,yo,1,iris,1 sisi,si,1,latigo,1 igual,y,1,latigo,1 vista,levantas,1,corte,1 brazos,tu,1,corte,1 resp,y,2,corte,1
ocho12,-,1,zoom,0 calle12,miras,1,latigo,0 solo12,adentro,1,iris,1 tusi,tú,1,corte,1 aprieta,aprieta,1,corte,1 cajon12,y,1,latigo,1 pluma12,con,1,zoom,1 conoces,lo,3,corte,1 camina,caminas,1,latigo,1 subes,y,2,latigoV,0
sil13,-,1,corte,1 rodillas,te,1,corte,0 papel13,te,2,corte,0 buscas,buscas,1,latigo,0 noesta,no,1,zoom,0 respiras,respiras,1,corte,1 buenas,buenas,1,corte,1 sonrie,alguien,1,latigo,1 contar,les,1,latigo,1 sefue,un,1,iris,1 perdio13,lo,1,latigo,1 volvio,y,1,latigo,1 padre,pero,1,iris,1 corrio,y,2,latigo,1 anse13,don,1,corte,1 pan13,la,1,corte,1 labios,tu,1,corte,1 cuenta,y,3,corte,1 voz13,ya,1,iris,1 nadie13,y,4,latigo,1
uno14,-,1,glitch,0 fila14,el,1,zoom,0 nova,no,1,latigo,0 camina14,camina,1,zoom,0 abve,tu,1,latigo,0 palido,y,1,zoom,0 manos,el,2,corte,0 igual14,igual,1,latigo,0 misma,la,3,barras,0 abre14,lo,2,zoom,0 notom,no,2,giro,0 dicem,dice,2,corte,0 mateo,mateo,1,glitch,0""")
_g=lambda s:[(int(p),*(lambda a:(a[0],int(a[1]) if len(a)>1 else 1))(w.split(':')),0) for l in s.strip().split('\n') for p,ws in [l.split(' ',1)] for w in ws.split()]
GOLPES=_g("""0 cuaderno nombre preparación entere abuelo:1
1 nadie traje adónde nunca juego
2 seis gallinas:1 perdías todas ramona:1 ninguna tiembla
3 ocho pan correr rápido
4 diez helados gigante chocolate limón doble cuarenta dolor histórico historias
5 quince rompió romperle dos tres difícil listo
6 qué espía astronauta gallinas falta arrancó evangelista evangelista:2 tú pizza
7 hoy ocho cuarenta corres cae perro gana bocadillo recuperas dos
8 puerta doscientas corbata ve te:2 toca ti
9 hiela doscientas gallinas pan helados esto decidiste preguntarme
12 ocho subes
14 levantado puerta ti pálido cuaderno igual tom mateo""")
SUSCRIBE=(6,'nadie',1); SUSCRIBE_OP=dict(x=265,y=950)
def sonido(H,S):
    globals().update(H); globals().update(S)
    def coro(f): u=tt(.16); return np.sin(2*np.pi*(f*u-900*u*u))*np.exp(-u*18)*np.minimum(1,u*80)
    def cacareo(f=620): return np.concatenate([coro(f),np.zeros(2400),coro(f*1.05),np.zeros(1800),coro(f*1.5)])
    def ladrido(): u=tt(.2); return np.tanh(4*np.sin(2*np.pi*(330*u-500*u*u))+ruido(.2,300,2500)*.8)*np.exp(-u*16)
    def papel(d=.35): u=tt(d); return ruido(d,2500,12000)*np.abs(np.sin(u*60))*np.sin(np.pi*u/d)
    def pasoS(): u=tt(.12); return ruido(.12,120,1400)*np.exp(-u*40)+.7*np.sin(2*np.pi*85*u)*np.exp(-u*30)
    def aplauso(d): return ruido(d,900,7000)*(.5+.5*np.abs(np.sin(tt(d)*41)))*np.minimum(1,tt(d)*3)*np.minimum(1,(d-tt(d))*1.5)
    def viento(d): u=tt(d); return ruido(d,150,900)*(.6+.4*np.sin(u*1.1))*np.minimum(1,u)*np.minimum(1,(d-u)*2)
    A=dict(Am=(110,220,261.6,329.6),F=(87.3,174.6,220,261.6),C=(130.8,196,261.6,329.6),G=(98,196,246.9,293.7),Em=(82.4,164.8,196,246.9),Dm=(73.4,146.8,220,293.7))
    fin_=T(14,'mateo')
    quieto=[(X['miro3'],X['diez']),(X['llorab'],X['cuarenta']),(X['siguiente'],X['evan']),(X['bocaa'],X['teve']),(X['baja9'],X['decid']),(X['nadie9'],X['ocho12']),(X['solo12'],X['subes']),(X['sil13'],X['rodillas']),(X['respiras'],X['uno14']),(X['palido'],X['manos']),(X['dicem'],END+1)]
    b=60/BPM; k=0; t=0; pro=['Am','F','C','G']; prisa=(X['corre7'],X['abre8'])
    while t<END-1:
        ac=A[pro[(k//8)%4]]
        if not any(a<=t<z for a,z in quieto):
            p=prisa[0]<=t<prisa[1]
            pon(mu,t,kick(),.55); pon(mu,t+b/2,hat(),.16); pon(mu,t+b/4,hat(),.07); pon(mu,t+.75*b,hat(),.07)
            if k%2: pon(mu,t,snare(),.26)
            if p: pon(mu,t+b/2,kick(),.4)
            for z in(0,.5): pon(mu,t+z*b,bajo(ac[0]/2 if ac[0]>90 else ac[0],b*.46),.17)
            for z in range(4): pon(mu,t+z*b/4,pling(ac[1+(k+z)%3]*2,.5),.055)
        t+=b; k+=1
    # colchon por tramos: mas presente en lo emotivo
    TR=[(0,'Dm',.2,5),('puerta1','Am',.16,0),('seis','C',.12,0),('miro3','Em',.3,0),('nota3','F',.32,0),('diez','C',.12,0),('llorab','F',.28,0),('cuarenta','G',.12,0),('quince','Am',.16,0),('refrescos','F',.18,0),('listo','Em',.22,6),('paraque','Am',.12,0),('siguiente','Em',.26,8),('evan','C',.28,0),('pizza','G',.1,0),('dir','Dm',.18,7),('corre7','Am',.12,0),('salonf','F',.2,0),('esc8','C',.22,0),('bocaa','Em',.2,6),('teve','Dm',.2,8),('hiela','Am',.26,9),('baja9','Dm',.3,0),('decid','Am',.24,9),('nadie9','Dm',.26,0),('frio','Am',.28,0),('pasos','Em',.3,0),('mano','F',.34,0),('une','C',.34,0),('semilla','F',.36,0),('sisi','G',.34,0),('igual','C',.38,0),('vista','Am',.34,0),('resp','Em',.3,0),('ocho12','Dm',.24,8),('solo12','Am',.28,0),('cajon12','F',.32,0),('conoces','C',.38,0),('subes','G',.3,0),('sil13','Dm',.2,5),('noesta','Am',.16,0),('buenas','F',.24,0),('contar','C',.28,0),('sefue','Am',.3,0),('perdio13','Dm',.32,0),('volvio','Em',.32,0),('padre','F',.36,0),('corrio','C',.44,0),('anse13','G',.36,0),('labios','F',.38,0),('cuenta','G',.38,0),('voz13','C',.44,0),('uno14','Dm',.24,8),('camina14','Am',.26,9),('palido','Em',.28,10),('igual14','Dm',.26,9),('notom','Am',.28,11)]
    ts=[(X[a] if a else 0) for a,*_ in TR]+[fin_-.25]
    for (a,ac,g,tr),i,j in zip(TR,ts,ts[1:]): pon(mu,i,cuerdas(j-i+(.4 if a!='notom' else 0),A[ac],.3,.5 if a!='notom' else .05,tr),g)
    for s in tomas[1:]:
        if s['tr']!='corte': pon(fx,s['t']-.24,whoosh(),.24 if not s['calma'] else .1)
        if not s['calma']: pon(fx,s['t'],impacto(),.18)
    for q in golpes: pon(fx,q,impacto(),.3); pon(fx,q-.2,whoosh(.24),.14)
    pon(fx,T(0,'cuaderno'),impacto(),1.); pon(fx,T(0,'cuaderno'),ruido(.3,80,1500)*np.exp(-tt(.3)*14),.5)
    for i in('pag1','fechas','nota2','nota3','nota4','nota5','pasa','dir','arranc','une','abre14'): pon(fx,X[i],papel(),.3)
    for p,w,n in((6,'arrancó',1),): pon(fx,T(p,w,n),papel(.6),.6)
    for i,w in enumerate((X['seis']+.7,X['cajon2']+.9,X['cuento']+.4,T(2,'gallina'),X['juegos']+.3,X['entrena']+.4,X['entrena']+1.2,T(9,'gallinas'))): pon(fx,w,cacareo(560+40*(i%3)),.22)
    for j in range(9): pon(fx,X['todas']+.15+j*.17,cacareo(520+60*(j%4)),.16)
    for a,z in(('corre3','anselmo'),('corre7','secae'),('siete52','salonf')):
        q=X[a]
        while q<X[z]: pon(fx,q,pasoS(),.4); q+=.19
    for a,z,s in(('traje','nunca',.36),('pasos','esel',.62),('vuelta','frio',.42),('camina','subes',.42),('nova','abve',.5)):
        q=X[a]+.1
        while q<X[z]: pon(fx,q,pasoS(),.55); q+=s
    pon(fx,T(3,'abrió')-.2,motor(.5)*np.linspace(.2,1,24000)[::-1]*.4,.2); pon(fx,T(8,'puerta')-.2,impacto(),.3)
    for i,w in enumerate((T(4,'chocolate'),T(4,'limón'),T(4,'fresa'),T(4,'helado'))): pon(fx,w,pop(),.4); pon(fx,w+.05,pling(1047*(1+.12*i),1.2),.2)
    for j in range(14): pon(fx,T(4,'cuarenta')+j*.06,pop(),.16); pon(fx,T(4,'cuarenta')+j*.06,pling(700+90*j,.4),.07)
    pon(fx,T(5,'rompió'),ruido(.5,900,9000)*np.exp(-tt(.5)*9),.55); pon(fx,T(5,'refrescos'),splash(),.18)
    for q,f in enumerate((523,659,784,1047,1319)): pon(fx,T(6,'evangelista')+q*.05,pling(f,2.4),.2); pon(fx,T(12,'subes')+q*.05,pling(f,2),.18); pon(fx,T(7,'recuperas')+q*.05,pling(f,1.4),.13)
    pon(fx,X['evan']-1.2,riser(1.2),.3); pon(fx,X['toca']-1,riser(1.),.26); pon(fx,fin_-1.6,riser(1.45),.5)
    for w in(X['perro']+.4,X['perro']+.75,X['negocia']+1.,X['gana']+.4,X['gana']+.7): pon(fx,w,ladrido(),.24)
    for w in(T(6,'ayer'),T(6,'pizza'),T(6,'mensaje'),T(6,'hablar')): pon(fx,w,pling(1760,.5),.16)
    q=X['reloj7']
    while q<X['abre8']: pon(fx,q,ruido(.05,1500,5000)*np.exp(-tt(.05)*90),.3); q+=.5
    for a,z,s in((X['bocaa'],X['teve'],.9),(X['hiela'],X['levanta'],.6),(X['resp'],X['calle12'],.8),(X['sil13'],X['buenas'],.75),(X['palido'],fin_-.3,.62)):
        q=a
        while q<z: pon(fx,q,latido(),.55); pon(fx,q+.17,latido(),.36); q+=s
    pon(fx,X['vas9'],viento(X['ocho12']-X['vas9']),.14); pon(fx,X['ocho12'],pling(262,3),.4); pon(fx,X['ocho12']+.8,pling(262,3),.3)
    u=tt(.9); pon(fx,T(8,'nada',2)-.5,np.sin(2*np.pi*2400*u)*np.minimum(1,u*9)*np.minimum(1,(.9-u)*4),.05)
    for f in(523,784,1047,1319): pon(fx,T(11,'igual'),pling(f,2.6),.15); pon(fx,T(13,'abrazarlo'),pling(f,2.8),.17); pon(fx,T(13,'voz'),pling(f*1.122,2.6),.15); pon(fx,T(11,'semilla')+.3,pling(f,2.2),.12)
    pon(fx,fin_-.02,impacto(),1.2); pon(fx,fin_,ruido(.5,80,1800)*np.exp(-tt(.5)*8),.5)
