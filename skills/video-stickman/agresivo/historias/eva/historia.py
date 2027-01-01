"""¿Y si Eva NO hubiera mordido la manzana? (horizontal, dialogo a dos voces, unos 6 min)."""
import numpy as np
ANCHO,ALTO,BPM=1920,1080,108
# por linea: parte | toma,palabra,aparicion,transicion,calma ...
_=lambda s:[(a[0],int(l.split(' ',1)[0]),None if a[1]=='-' else a[1],int(a[2]),a[3],int(a[4])) for l in s.strip().split('\n') for a in (x.split(',') for x in l.split(' ',1)[1].split())]
TOMAS=_("""0 pre0,-,1,corte,0 pre1,y,1,zoom,0
1 mano,-,1,zoom,0 jard,una,1,zoom,0 serp0,si,1,latigo,0 muerte,entrará,1,glitch,0 hoyno,pero,1,zoom,0 que0,hoy,2,giro,0
2 cae,-,1,latigoV,0
3 quien,-,1,zoom,0 nosales,no,1,latigo,0
4 simata,-,1,latigo,0 arbol0,quién,1,zoom,0
5 hola,-,1,corte,0
6 alfinal,-,1,latigo,0
7 porquef,-,1,zoom,0
8 creer,-,1,latigo,0
9 nombre,-,1,zoom,0
10 biblia,-,1,barras,0 evam,eva,1,zoom,0 suelta,aquí,1,giro,0
11 manz,-,1,latigo,0
12 frut,-,1,glitch,0
13 uno,-,1,zoom,0
14 cae2,-,1,latigo,0 cambia,y,1,iris,0
15 primero,-,1,giro,0
16 calle,-,1,latigo,0 bolsi,y,1,zoom,0
17 nobol,-,1,latigo,0 robado,me,1,glitch,0
18 nadier,-,1,zoom,0 sincand,así,1,latigo,0
19 claves,-,1,latigo,0
20 clavno,-,1,corte,0
21 gusta,-,1,barras,0 espera2,pero,1,zoom,0 ladr,qué,1,glitch,0
22 nofruta,-,1,zoom,0 sierpe,fue,2,latigo,0 desob,y,1,glitch,0
23 quedijo,-,1,latigoV,0
24 nomor,-,1,zoom,0 esconde,y,1,latigo,0
25 mentia,-,1,zoom,0
26 eso,-,1,barras,0 ficA,no,2,latigo,0 ficB,miento,1,corte,0 ficC,y,2,corte,0
27 todoeso,-,1,latigo,0
28 piensa,-,1,zoom,0
29 silba,-,1,latigo,0
30 empate,-,1,zoom,0
31 vuela,-,1,iris,0 carcel,sin,1,latigo,0 guerra,sin,2,giro,0 leon1,un,1,latigo,0
32 yoveja,-,1,zoom,0
33 ronca,-,1,glitch,0
34 hospi,-,1,latigo,0
35 vacio,-,1,zoom,0
36 cemen,-,1,latigo,0
37 parque,-,1,iris,0
38 nadiem,-,1,zoom,1
39 nadie4,-,1,corte,1
40 miabu,-,1,corte,1
41 niella,-,1,corte,1
42 quees,-,1,latigo,0
43 elque,-,1,corte,0
44 plazaA,-,1,zoom,0
45 nomires,-,1,corte,0
46 sigue,-,1,glitch,0 perfe,el,1,latigo,0 noquita,y,1,zoom,0
47 no46,-,1,corte,0
48 porque47,-,1,zoom,0
49 algopeor,-,1,latigo,0
50 morirse,-,1,zoom,0
51 nocuentas,-,1,latigo,0
52 doscosas,-,1,glitch,0 unaes,una,1,latigo,0 laotra,la,1,latigo,0
53 abre6,-,1,iris,1
54 murio,-,1,corte,1
55 abuela,-,1,zoom,0
56 sonrie,-,1,corte,1 quetom,y,1,corte,1
57 conoce1,-,1,corte,1
58 conoce2,-,1,corte,1
59 enfer,-,1,iris,1 pierna,un,1,latigo,0 llevo,ella,1,latigo,0 encima,y,1,latigo,0 rieron,se,3,zoom,0 boda,que,1,giro,0
60 nadierom,-,1,latigo,1
61 no60,-,1,corte,1
62 conocie,-,1,corte,1
63 no62,-,1,corte,1
64 yyo,-,1,corte,1
65 nonac,-,1,corte,1
66 borro,-,1,iris,1
67 volver,-,1,corte,1
68 comosabes,-,1,corte,1
69 pormi,-,1,corte,1
70 nohagas,-,1,corte,1
71 tiembla,-,1,latigo,0
72 nodure,-,1,zoom,0
73 porque72,-,1,corte,0
74 plaza8,-,1,latigo,0 hombre,ves,1,zoom,0 ahisigue,aquí,1,iris,0 lunes,dijo,1,latigo,0 martes,y,1,latigo,0 miles,lleva,1,glitch,0 nono,diciendo,1,zoom,0
75 yhoy,-,1,latigo,0
76 cansa,-,1,corte,1 casi,de,1,corte,1
77 adanno,-,1,latigo,0
78 muerde,-,1,corte,0
79 rompe9,-,1,zoom,0 quitalo,quítalo,1,zoom,0 quitaA,quita,1,latigo,0
80 pense,-,1,corte,0 rebob,volvamos,1,corte,0 loquito,lo,2,zoom,0
81 funciona,-,1,barras,0
82 equiv,-,1,latigo,0
83 bien,-,1,zoom,0
84 irse,-,1,latigo,0
85 barrot,-,1,zoom,0
86 dimelo,-,1,corte,0
87 jaula,-,1,corte,1
88 puso,-,1,iris,1 nodice,pero,1,corte,1 dime,dime,1,latigo,1 obligo,si,1,zoom,1 quieres,me,1,corte,1
89 no88,-,1,corte,1
90 elegir1,-,1,corte,1 elegir2,para,1,zoom,1
91 vale9,-,1,latigo,1 enfermo,y,1,corte,1
92 nada9,-,1,corte,1
93 entonces,-,1,corte,1
94 nose,-,1,corte,1
95 masb,-,1,iris,1 ropa,antes,1,corte,1 frio,yo,1,corte,1
96 cuido,-,1,corte,1
97 otravez,-,1,glitch,0
98 sinjaula,-,1,corte,0 havuelto,el,1,zoom,0 yamord,y,1,latigo,0 seacaba,este,1,zoom,0
99 yyo10,-,1,zoom,0
100 puertaz,-,1,latigo,0 corre,corre,1,zoom,0
101 abu10,-,1,iris,1
102 nosabe,-,1,corte,1 temblar,pero,1,corte,1 plato,le,1,corte,1 comiste,y,1,corte,1
103 todosd,-,1,corte,1 gracias,gracias,1,corte,1
104 launa,-,1,corte,1 dinos,con,1,corte,1
105 helvuelto,-,1,corte,1
106 rica,-,1,corte,1
107 espera10,-,1,corte,0 nunca10,yo,1,zoom,0
108 sabes1,-,1,corte,0 sabes2,sabes,2,latigo,0 temblo,y,1,latigo,0
109 deja,-,1,corte,1
110 sombra,-,1,corte,1""")
_g=lambda s:[(int(l.split(' ',1)[0]),*(lambda a:(a[0],int(a[1]) if len(a)>1 else 1))(w.split(':')),0) for l in s.strip().split('\n') for w in l.split(' ',1)[1].split()]
GOLPES=_g("""0 cambia
1 morder muerde muerte no
2 perdón
4 árbol
8 tom
10 eva adán manzana
11 manzana
12 fruto
13 uno
14 suelo cambia
16 calle llaves
17 robado
18 roba inventó
20 contraseñas
21 ladrones
22 fruta serpiente dios
24 moriréis
26 candado
28 mentiste
30 empatados
31 cárceles guerras
33 ronca
37 parques
44 árbol
46 sigue quita
49 peor
52 dos árbol puerta
55 abuela
59 pierna sopa encima
74 adán lunes martes miles no:2
77 no
79 rompe quítalo quita
80 quito
81 funciona
82 equivocarse
84 irse
97 rompe
98 árbol mordió
100 corre
107 nunca
108 servilleta""")
SUSCRIBE=(33,'fuerte',1); SUSCRIBE_OP=dict(x=1640,y=130)
def sonido(H,S):
    globals().update(H); globals().update(S)
    A=dict(Am=(110,220,261.6,329.6),F=(87.3,174.6,220,261.6),C=(130.8,196,261.6,329.6),G=(98,196,246.9,293.7),Em=(82.4,164.8,196,246.9),Dm=(73.4,146.8,220,293.7))
    def pasoS(): u=tt(.12); return ruido(.12,120,1400)*np.exp(-u*40)+.7*np.sin(2*np.pi*85*u)*np.exp(-u*30)
    def papel(d=.35): u=tt(d); return ruido(d,2500,12000)*np.abs(np.sin(u*60))*np.sin(np.pi*u/d)
    def madera(): u=tt(.25); return (np.sin(2*np.pi*210*u)+.5*np.sin(2*np.pi*470*u))*np.exp(-u*26)+ruido(.25,300,2500)*np.exp(-u*40)*.6
    def metal(f=520): u=tt(1.4); return sum(np.sin(2*np.pi*f*k*u)/(i+1) for i,k in enumerate((1,2.76,5.4)))*np.exp(-u*5)*.5
    def ronquido(d,f): u=tt(d); return np.tanh(3*np.sin(2*np.pi*f*u)*(.5+.5*np.sin(2*np.pi*23*u)))*np.sin(np.pi*u/d)**.8
    def temblor(d): u=tt(d); return ruido(d,25,160)*(.6+.4*np.sin(u*13))*np.minimum(1,u*3)*np.minimum(1,(d-u)*3)
    def crujido(): u=tt(.45); return (ruido(.45,900,8000)*(np.abs(np.sin(u*90))**3)+.6*ruido(.45,200,1800))*np.exp(-u*9)
    def viento(d): u=tt(d); return ruido(d,150,900)*(.6+.4*np.sin(u*1.1))*np.minimum(1,u)*np.minimum(1,(d-u)*2)
    def silbido(f0,f1,d): u=tt(d); return np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,len(u))+9*np.sin(u*34))/SR)*np.sin(np.pi*u/d)**.6
    b=60/BPM
    quieto=[(X['arbol0'],X['alfinal']),(X['nombre'],X['biblia']),(X['piensa'],X['silba']),(X['nadiem'],X['quees']),(X['elque'],X['sigue']),(X['no46'],X['porque47']),(X['morirse'],X['doscosas']),(X['abre6'],X['pierna']),(X['nadierom'],X['ahisigue']),(X['yhoy'],X['rompe9']),(X['pense'],X['rebob']),(X['barrot'],X['otravez']),(X['abu10'],END+1)]
    k=0; t=0; pro=['Am','F','C','G']
    while t<END-1:
        ac=A[pro[(k//8)%4]]
        if not any(a<=t<z for a,z in quieto):
            p=X['otravez']<=t<X['abu10'] or X['miles']<=t<X['yhoy']
            pon(mu,t,kick(),.52); pon(mu,t+b/2,hat(),.15); pon(mu,t+b/4,hat(),.06); pon(mu,t+.75*b,hat(),.06)
            if k%2: pon(mu,t,snare(),.24)
            if p: pon(mu,t+b/2,kick(),.4)
            for z in(0,.5): pon(mu,t+z*b,bajo(ac[0]/2 if ac[0]>90 else ac[0],b*.46),.16)
            for z in range(4): pon(mu,t+z*b/4,pling(ac[1+(k+z)%3]*2,.5),.05)
        t+=b; k+=1
    TR=[(None,'Em',.34,8),('mano','C',.2,0),('serp0','Dm',.22,6),('hoyno','C',.16,0),('simata','Am',.2,0),('alfinal','F',.16,0),('nombre','Em',.24,7),('biblia','C',.16,0),('cambia','F',.3,0),('primero','C',.14,0),('espera2','Dm',.18,0),('sierpe','Em',.24,6),('eso','Am',.16,0),('piensa','Dm',.22,5),('silba','C',.12,0),('vuela','F',.24,0),('leon1','C',.16,0),('nadiem','Am',.26,0),('miabu','F',.3,0),('quees','Dm',.22,8),('plazaA','Am',.28,8),('perfe','Em',.2,0),('algopeor','Dm',.26,8),('doscosas','Am',.24,6),('abre6','F',.34,0),('abuela','C',.4,0),('quetom','Am',.28,0),('conoce2','Em',.28,0),('enfer','F',.28,0),('encima','C',.24,0),('boda','G',.32,0),('nadierom','Am',.28,0),('conocie','Dm',.3,0),('nonac','Am',.34,0),('volver','F',.36,0),('comosabes','Em',.28,0),('pormi','F',.34,0),('nohagas','Dm',.32,0),('tiembla','Em',.24,6),('plaza8','Am',.22,0),('miles','Dm',.2,8),('yhoy','Em',.26,9),('cansa','Dm',.28,10),('muerde','Am',.28,9),('pense','Dm',.28,0),('rebob','G',.16,8),('loquito','C',.26,0),('equiv','Am',.2,6),('irse','Em',.24,8),('jaula','Dm',.3,0),('puso','F',.28,0),('obligo','Am',.28,0),('elegir1','C',.42,0),('vale9','Em',.26,0),('nada9','Am',.24,0),('nose','F',.26,0),('ropa','C',.38,0),('cuido','G',.34,0),('otravez','Am',.28,10),('seacaba','Dm',.28,10),('corre','G',.28,11),('abu10','F',.34,0),('comiste','C',.42,0),('todosd','F',.36,0),('dinos','G',.34,0),('helvuelto','C',.44,0),('rica','F',.38,0),('espera10','Em',.24,0),('sabes1','Am',.26,7),('deja','Dm',.28,8),('sombra','Em',.3,10)]
    ts=[X[a] if a else 0 for a,*_ in TR]+[END-.35]
    for(a,ac,g,tr),i,j in zip(TR,ts,ts[1:]): pon(mu,i,cuerdas(j-i+(.4 if a!='sombra' else 0),A[ac],.3,.5 if a!='sombra' else .05,tr),g)
    for s in tomas[1:]:
        if s['tr']!='corte': pon(fx,s['t']-.24,whoosh(),.22 if not s['calma'] else .09)
        if not s['calma'] and s['tr']!='corte': pon(fx,s['t'],impacto(),.14)
    for q in golpes: pon(fx,q,impacto(),.26); pon(fx,q-.2,whoosh(.24),.12)
    pon(fx,X['cae']-.05,silbido(1500,380,.4),.14); pon(fx,X['cae']+.34,splash(),.3); pon(fx,X['cae']+.34,impacto(),.6)
    pon(fx,T(1,'muerte'),impacto(),.9)
    z=X['pre1']; pon(fx,0,riser(z),.5); pon(fx,0,temblor(z),.35); pon(fx,z,crujido(),1.1); pon(fx,z,impacto(),1.); pon(fx,z,snare(),.5)
    d=.6; u=tt(d); q=X['mano']-.64; pon(fx,q,silbido(420,1900,d),.1); pon(fx,q,ruido(d,900,7000)*np.abs(np.sin(u*52)),.16); pon(fx,X['mano'],impacto(),.5)
    for i in('biblia','puso','masb','enfer','pierna','llevo','boda'): pon(fx,X[i],papel(),.32)
    pon(fx,X['cae2']+.9,madera(),.4); pon(fx,X['cambia']-.9,riser(.9),.26)
    for q,f in enumerate((523,659,784,1047,1319)):
        for w in(X['cambia']+.1,T(13,'uno'),T(37,'parques'),T(55,'abuela'),T(67,'volver'),T(81,'funciona'),T(90,'dejó'),T(95,'hizo'),X['helvuelto']): pon(fx,w+q*.05,pling(f,2.),.13)
    for w in(T(19,'contraseñas'),T(54,'murió'),T(52,'dos'),T(29,'siguiente')): pon(fx,w,pop(),.4)
    for i in range(4): pon(fx,T(18,'inventó')+i*.13+.35,metal(620+90*i),.2)
    for i,w in enumerate(('creo','escondo','miento','robo','candado')): pon(fx,T(26,w)+.26,madera(),.8)
    pon(fx,X['silba']+.1,silbido(1100,1500,.35),.07); pon(fx,X['silba']+.5,silbido(1500,1250,.5),.07)
    pon(fx,X['leon1']+.3,ronquido(1.2,62),.14); pon(fx,T(33,'ronca')-.05,ronquido(1.5,88),.42)
    pon(fx,T(34,'hospitales'),pop(),.25)
    for a,z,s in((X['nadiem'],X['quees'],.95),(X['morirse'],X['nocuentas'],.85),(X['quetom'],X['enfer'],.95),(X['cansa'],X['adanno'],.62),(X['enfermo'],X['nada9'],.9),(X['temblar'],X['plato'],.6),(X['sombra'],END-.5,.7)):
        q=a
        while q<z: pon(fx,q,latido(),.5); pon(fx,q+.17,latido(),.32); q+=s
    pon(fx,X['plazaA']-1,riser(1.),.24); pon(fx,X['plazaA'],impacto(),.9); pon(fx,X['plazaA'],temblor(2.2),.4)
    pon(fx,X['abre6']+.1,silbido(260,420,.5),.06)
    pon(fx,T(59,'cayó')+.05,splash(),.45)
    for i in range(6): pon(fx,X['rieron']+i*.14,pop(),.2)
    for a,z,s in(('plaza8','hombre',.32),('abuela','sonrie',.24)):
        q=X[a]+.1
        while q<X[z] and q<X[a]+1.6: pon(fx,q,pasoS(),.45); q+=s
    for w in(T(74,'lunes'),T(74,'martes')): pon(fx,w-.2,papel(),.4); pon(fx,w+.1,madera(),.5)
    q=X['miles']
    while q<X['yhoy']: pon(fx,q,ruido(.05,1500,5000)*np.exp(-tt(.05)*90),.4); q+=.2
    m=T(78,'muerde')+.12; pon(fx,m,crujido(),1.1); pon(fx,m,impacto(),1.1)
    for a,z in(('rompe9','pense'),('otravez','abu10')): pon(fx,X[a],temblor(X[z]-X[a]),.5)
    for i in range(7): pon(fx,X['rebob']+i*.14,silbido(500+150*i,900+200*i,.16),.07)
    for w,n in((T(82,'equivocarse'),2),(T(84,'puede'),4),(T(87,'jaula'),1),(T(88,'obligo'),4)):
        for i in range(n): pon(fx,w+i*.17,metal(300+40*i),.34)
    pon(fx,T(90,'dejó')-.1,metal(440),.2)
    pon(fx,X['frio'],viento(X['cuido']-X['frio']),.16)
    q=X['corre']
    while q<X['abu10']: pon(fx,q,pasoS(),.5); q+=.17
    pon(fx,T(102,'acerca')+.2,madera(),.35); pon(fx,T(104,'una'),pling(262,3),.3)
    pon(fx,X['helvuelto']-.7,riser(.7),.2); pon(fx,X['helvuelto'],pling(1047,2.6),.25)
    pon(fx,X['espera10'],metal(900),.12)
    # una silla se mueve detras de la camara
    u=tt(.5); pon(fx,X['sombra']-.95,np.sign(np.sin(2*np.pi*np.cumsum(150+60*np.sin(u*20))/SR))*ruido(.5,200,2600)*np.sin(np.pi*u/.5),.3); pon(fx,X['sombra']-.35,madera(),.45); pon(fx,X['sombra']+.2,pasoS(),.5); pon(fx,X['sombra']+.75,pasoS(),.6)
    pon(fx,END-.45,impacto(),.9)
