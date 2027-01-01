"""«¿Volverias a casa despues de 5 anos?» (horizontal, 5 min). Segunda parte de El cuaderno; se entiende sola."""
import numpy as np
BASE='cuaderno'; ANCHO,ALTO,BPM=1920,1080,104
# toma, palabra que la dispara (- = inicio de la parte), aparicion, transicion, calma. Una linea por parte del guion
_=lambda s:[(a[0],p,None if a[1]=='-' else a[1],int(a[2]),a[3],int(a[4])) for p,l in enumerate(s.strip().split('\n')) for a in (x.split(',') for x in l.split())]
TOMAS=_("""m1a,-,1,corte,0 m1b,tres,1,zoom,0 m1c,desde,1,latigo,0 m1d,llevas,1,zoom,0 m1e,y,1,glitch,0 m1f,la,3,barras,0 m1g,es,1,corte,1 m1h,o,1,glitch,0
m2a,-,1,iris,0 m2b,y,1,zoom,0 m2c,es,2,latigo,0 m2d,pero,1,corte,1 m2e,él,1,iris,0 m2f,todos,1,latigoV,0 m2g,nunca,1,latigo,0 m2h,nunca,2,zoom,0 m2i,te,5,corte,1 m2j,y,2,zoom,0
m3a,-,1,giro,0 m3b,el,1,iris,0 m3c,y,1,latigo,0 m3d,tú,1,zoom,0 m3e,hasta,1,barras,0 m3f,y,2,glitch,0 m3g,con,2,latigo,0 m3h,con,3,corte,1 m3i,era,2,zoom,0 m3j,y,3,glitch,0
m4a,-,1,barras,0 m4b,te,1,zoom,0 m4c,y,1,latigo,0 m4d,a,1,iris,0 m4e,cerraste,1,zoom,0 m4f,pero,1,latigo,0 m4g,traía,1,giro,0 m4h,te,2,corte,1 m4i,habrías,1,corte,1 m4j,esa,2,latigo,1
m5a,-,1,latigoV,0 m5b,un,3,zoom,0 m5c,la,1,iris,1 m5d,y,1,latigo,0 m5e,nunca,1,zoom,0 m5f,por,1,glitch,0
m6a,-,1,iris,0 m6b,y,1,glitch,0 m6c,es,1,zoom,0 m6d,pasas,1,latigo,0 m6e,abre,1,zoom,0 m6f,no,1,corte,0 m6g,ramona,3,glitch,0 m6h,se,1,barras,0 m6i,te,2,latigo,0
m7a,-,1,corte,1 m7b,dejas,1,corte,1 m7c,mueve,1,corte,1 m7d,él,1,corte,1 m7e,está,2,zoom,1 m7f,lo,1,corte,1 m7g,y,1,iris,1 m7h,mateo,1,zoom,0
m8a,-,1,corte,1 m8b,subes,1,zoom,1 m8c,levantas,1,corte,1 m8d,y,1,glitch,0 m8e,es,2,zoom,0 m8f,tú,1,latigo,0 m8g,mi,1,barras,0 m8h,y,3,iris,0 m8i,con,1,latigo,0 m8j,podrías,1,corte,1
m9a,-,1,corte,1 m9b,tom,1,corte,1 m9c,y,1,corte,1 m9d,eras,1,zoom,0 m9e,esa,1,iris,1 m9f,antes,1,corte,1 m9g,quieres,1,corte,1 m9h,dejas,1,corte,1 m9i,y,2,corte,1
m10a,-,1,latigo,0 m10b,y,1,zoom,0 m10c,se,1,corte,1 m10d,das,1,latigo,0 m10e,el,2,zoom,0 m10f,y,2,glitch,0 m10g,corres,1,latigo,0 m10h,caes,1,zoom,0
m11a,-,1,corte,1 m11b,pero,1,iris,1 m11c,fue,1,corte,1 m11d,nunca,1,zoom,1 m11e,cada,1,corte,1 m11f,cada,2,latigo,1 m11g,más,1,zoom,1
m12a,-,1,corte,1 m12b,te,1,corte,0 m12c,el,2,zoom,1 m12d,en,2,corte,1 m12e,no,1,corte,1 m12f,así,1,zoom,0 m12g,y,3,latigo,0 m12h,detrás,1,iris,1 m12i,tom,2,corte,1
m13a,-,1,corte,1 m13b,no,1,zoom,1 m13c,terminar,1,corte,1
m14a,-,1,iris,1 m14b,alrededor,1,latigo,1 m14c,mañana,1,zoom,0 m14d,miras,1,corte,1 m14e,tom,2,corte,1 m14f,abre,1,corte,1 m14g,y,2,latigo,0 m14h,miras,2,corte,1 m14i,él,1,corte,1 m14j,dios,1,corte,1
m15a,-,1,latigo,1 m15b,el,2,zoom,0 m15c,tom,1,latigo,0 m15d,el,3,corte,1 m15e,le,1,zoom,0 m15f,tom,2,corte,1 m15g,ese,1,zoom,0 m15h,y,2,corte,0""")
_g=lambda s:[(int(p),*(lambda a:(a[0],int(a[1]) if len(a)>1 else 1))(w.split(':')),0) for l in s.strip().split('\n') for p,ws in [l.split(' ',1)] for w in ws.split()]
GOLPES=_g("""0 dos tres platos cinco ocho siempre nunca
1 mateo no otro mesa domingos puerta razón
2 timbre no cuentos helados sábado silla tom gritaste repuesto
3 rompiste timbre corriste tres puños pelear frío
4 mes cuaderno pegada nunca vuelvas
5 pisas ramona ojo no no:2 no:3 sí luz tiras
6 mateo
7 abre tom cuaderno perdió buscándote
8 eras
9 lanzas charco giras abre borrando corres rodillas
11 timbre:2 otra otra:2 corre
13 uno
14 cuarto tres nombre padre""")
SUSCRIBE=(7,'dice',1); SUSCRIBE_OP=dict(x=265,y=950)
def sonido(H,S):
    globals().update(H); globals().update(S)
    def coro(f): u=tt(.16); return np.sin(2*np.pi*(f*u-900*u*u))*np.exp(-u*18)*np.minimum(1,u*80)
    def cacareo(f=620): return np.concatenate([coro(f),np.zeros(2400),coro(f*1.05),np.zeros(1800),coro(f*1.5)])
    def papel(d=.35): u=tt(d); return ruido(d,2500,12000)*np.abs(np.sin(u*60))*np.sin(np.pi*u/d)
    def pasoS(): u=tt(.12); return ruido(.12,120,1400)*np.exp(-u*40)+.7*np.sin(2*np.pi*85*u)*np.exp(-u*30)
    def lluvia(d): u=tt(d); return ruido(d,900,9000)*(.8+.2*np.sin(u*.9))*np.minimum(1,u*2)*np.minimum(1,(d-u)*2)
    def ring(): # timbre de bicicleta: dos golpes metalicos
        o=np.zeros(int(1.5*SR))
        for k,q in enumerate((0,.11,.22,.33)):
            u=tt(1.1); s=sum(a*np.sin(2*np.pi*f*u) for f,a in((2093,1),(2637*1.01,.6),(4186*1.02,.35)))*np.exp(-u*(4.5))*np.minimum(1,u*900); i=int(q*SR); o[i:i+len(s)]+=s*(1 if k%2==0 else .8)
        return o*.4
    def toc(): u=tt(.22); return np.sin(2*np.pi*(150*u-120*u*u))*np.exp(-u*26)+ruido(.22,300,2200)*np.exp(-u*60)*.6
    A=dict(Am=(110,220,261.6,329.6),F=(87.3,174.6,220,261.6),C=(130.8,196,261.6,329.6),G=(98,196,246.9,293.7),Em=(82.4,164.8,196,246.9),Dm=(73.4,146.8,220,293.7))
    fin_=END-2.3
    quieto=[(X['m1g'],X['m1h']),(X['m2d'],X['m2e']),(X['m2i'],X['m2j']),(X['m3h'],X['m3i']),(X['m4h'],X['m5a']),(X['m5c'],X['m5d']),(X['m6d'],X['m6g']),(X['m7a'],X['m8d']),(X['m8j'],X['m10a']),(X['m10c'],X['m10d']),(X['m11a'],X['m12f']),(X['m12h'],X['m14c']),(X['m14d'],X['m14g']),(X['m14h'],X['m15b']),(X['m15d'],END)]
    b=60/BPM; k=0; t=0; pro=['Am','F','C','G']; prisa=[(X['m4c'],X['m4d']),(X['m10d'],X['m11a'])]
    while t<END-1:
        ac=A[pro[(k//8)%4]]
        if not any(a<=t<z for a,z in quieto):
            pon(mu,t,kick(),.55); pon(mu,t+b/2,hat(),.16); pon(mu,t+b/4,hat(),.07); pon(mu,t+.75*b,hat(),.07)
            if k%2: pon(mu,t,snare(),.26)
            if any(a<=t<z for a,z in prisa): pon(mu,t+b/2,kick(),.4)
            for z in(0,.5): pon(mu,t+z*b,bajo(ac[0]/2 if ac[0]>90 else ac[0],b*.46),.17)
            for z in range(4): pon(mu,t+z*b/4,pling(ac[1+(k+z)%3]*2,.5),.055)
        t+=b; k+=1
    TR=[(0,'Am',.2,5),('m2a','Dm',.16,0),('m2e','C',.2,0),('m2i','Em',.26,0),('m3b','C',.16,0),('m3h','Em',.28,0),('m4a','Am',.16,0),('m4h','F',.26,0),('m5a','Dm',.2,0),('m5e','Am',.24,0),('m6a','Dm',.16,0),('m7a','Em',.26,0),('m7d','F',.28,0),('m7h','C',.34,0),('m8a','Am',.28,0),('m8d','G',.16,0),('m8j','Em',.26,0),('m9d','Am',.32,0),('m9g','Em',.3,0),('m10a','Dm',.18,0),('m11a','F',.32,0),('m11d','C',.34,0),('m11f','G',.34,0),('m12a','Am',.24,0),('m12c','F',.32,0),('m12g','C',.34,0),('m12h','G',.32,0),('m13a','Am',.3,0),('m13b','F',.42,0),('m13c','C',.42,0),('m14a','F',.26,0),('m14d','Em',.2,0),('m14g','C',.18,0),('m14h','Am',.22,0),('m14j','F',.36,0),('m15a','Dm',.22,0),('m15d','Am',.26,0),('m15g','Dm',.34,6)]
    ts=[(X[a] if a else 0) for a,*_ in TR]+[X['m15h']+.2]
    for (a,ac,gg,tr),i,j in zip(TR,ts,ts[1:]): pon(mu,i,cuerdas(j-i+(.4 if a!='m15g' else 0),A[ac],.3,.5 if a!='m15g' else .05,tr),gg)
    for s in tomas[1:]:
        if s['tr']!='corte': pon(fx,s['t']-.24,whoosh(),.24 if not s['calma'] else .1)
        if not s['calma']: pon(fx,s['t'],impacto(),.18)
    for q in golpes: pon(fx,q,impacto(),.3); pon(fx,q-.2,whoosh(.24),.14)
    for a,z,v_ in((0,X['m2a'],.1),('m2i','m3a',.06),('m6a','m8d',.05),('m8f','m8g',.05),('m9a','m11a',.08),('m12a','m14a',.08),('m15h',None,.05)):
        i=X[a] if a else 0; j=END if z is None else X[z] if isinstance(z,str) else z; pon(fx,i,lluvia(j-i),v_)
    pon(fx,T(0,'dos'),impacto(),.9)
    for i in range(4): pon(fx,X['m1f']+.2+i*.14,impacto(),.45); pon(fx,X['m2f']+i*.13,pop(),.35)
    for i in range(3): pon(fx,T(0,'tres')+i*.22,pling(1047*(1+.12*i),1.),.2)
    pon(fx,T(2,'timbre')+.5,ring(),.26)  # tras la palabra, para no taparla
    for w in(X['m3b']+.6,X['m3g']+.4,X['m2f']+.9): pon(fx,w,cacareo(560),.18)
    pon(fx,T(3,'rompiste'),ruido(.6,900,9000)*np.exp(-tt(.6)*8),.7); pon(fx,T(3,'rompiste')+.1,ring(),.2)
    for i in range(3): pon(fx,T(3,'llamó')+i*.2,toc(),.6)
    for i in range(5): pon(fx,X['m3c']+i*.16,pop(),.3)
    pon(fx,T(3,'refresco'),splash(),.2); pon(fx,T(13,'pone')+.35,impacto(),.25); pon(fx,X['m5a']+.25,impacto(),.6)
    for i in('m5b','m5d','m10e','m10f','m11a','m11d','m14j'): pon(fx,X[i],papel(),.28)
    for w in(X['m6g']+.05,X['m6g']+.5,X['m6g']+.95): pon(fx,w,cacareo(700),.45)
    pon(fx,T(5,'luz')-.1,pling(1760,1.),.25); pon(fx,X['m6e']-.0,riser(.8),.2)
    for a,z,s in(('m4c','m4d',.19),('m10g','m10h',.18),('m1c','m1d',.6),('m2i','m2j',.5),('m9i','m10a',.55),('m10a','m10b',.36),('m10d','m10e',.42),('m12g','m12h',.24),('m9f','m9g',.5)):
        q=X[a]+.1
        while q<X[z]: pon(fx,q,pasoS(),.5); q+=s
    pon(fx,T(7,'escalón'),pasoS(),.8); pon(fx,T(7,'otro'),pasoS(),.8); pon(fx,T(7,'abre')-.2,motor(.5)*np.linspace(.2,1,24000)[::-1]*.4,.2)
    pon(fx,T(9,'charco')+.1,splash(),.6); pon(fx,T(9,'charco')+.1,impacto(),.4)
    pon(fx,X['m8d']-1.1,riser(1.),.24); pon(fx,X['m9d']-1,riser(.95),.16); pon(fx,X['m15h']-1.2,riser(1.15),.4)
    for f in(523,659,784,1047): pon(fx,T(6,'mateo'),pling(f,2.6),.15); pon(fx,T(10,'repuesto'),pling(f,2.4),.12); pon(fx,X['m13b']+.1,pling(f*1.122,2.8),.15); pon(fx,T(13,'mesa')+.45,pling(f,2.6),.13)
    pon(fx,T(11,'timbre')+.5,ring(),.4); pon(fx,T(11,'timbre',2)+.5,ring(),.5); pon(fx,T(11,'otra'),ring(),.55); pon(fx,T(11,'otra',2),ring(),.6)
    for w in(X['m12g']+.3,X['m12g']+.9): pon(fx,w,ring(),.35)
    for a,z,s in((X['m1g'],X['m1h'],.7),(X['m7b'],X['m7c'],.75),(X['m8j'],X['m9d'],.8),(X['m15f'],X['m15h'],.62)):
        q=a
        while q<z: pon(fx,q,latido(),.5); pon(fx,q+.17,latido(),.32); q+=s
    # ganchos: trueno, cristal y latidos
    def trueno(): u=tt(2.2); return (ruido(2.2,30,260)*3+ruido(2.2,200,2500)*.5*np.exp(-u*9))*np.exp(-u*1.9)*np.minimum(1,u*60)
    def cristal(): u=tt(.9); return ruido(.9,2500,14000)*np.exp(-u*14)+sum(np.sin(2*np.pi*f*u)*np.exp(-u*(9+i*3))*.16 for i,f in enumerate((3120,4270,5330,6810)))
    pon(fx,.92,trueno(),.55)
    for i in range(3): pon(fx,T(0,'tres')-.1+i*.2,impacto(),.5)
    for q in(T(0,'nunca'),T(2,'repuesto'),T(3,'rompiste'),T(8,'eras')): pon(fx,q,cristal(),.42)
    pon(fx,T(0,'siempre'),motor(.5)*.3,.3); pon(fx,T(0,'nunca'),impacto(),.9)
    for o in(.25,.6,.95): pon(fx,fin_+o,cristal(),.4)
    for i,o in enumerate((.25,.6,.95)): pon(fx,fin_+o,toc(),1.1+.2*i); pon(fx,fin_+o,impacto(),.3+.15*i)
