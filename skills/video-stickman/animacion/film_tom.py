"""Tom y los 20 dolares. Uso: python3 film_tom.py CARPETA t SEG...  |  python3 film_tom.py CARPETA full
CARPETA contiene tiempos.json y audio.wav (ver voz.py, tiempos.py, sonido.py)."""
import sys,json,math,re,subprocess,cairo
from multiprocessing import Pool
from stick import *
import oficial
AN,AL,FPS=1080,1920,30; D=sys.argv[1]; J=json.load(open(D+'/tiempos.json')); P=J['partes']; TOT=J['total']; S=1330
lim=lambda s:re.sub(r'\W','',s.lower())
def T(b,w,n=1,fin=False):
    for a,z,x in P[b]['pal']:
        if lim(x)==w:
            n-=1
            if n==0: return z if fin else a
    raise KeyError((b,w))
CORTE=[p['ini']-.12 for p in P]+[TOT]; CORTE[0]=0
def par(t,s=0): q=(t+s)%3.1; return 0.15+abs(q-.08)/.08*.85 if q<.16 else 1
def paso(t,v=1.6,am=70,alto=38):
    a=t*v*2*math.pi
    f=lambda p:(math.cos(a+p)*am,-max(0,math.sin(a+p))*-1*-alto)
    return f(0),f(math.pi),abs(math.sin(a))*-9
def camina(c,x,y,s,t,v=1.6,am=70,**k):
    pi,pd,b=paso(t,v,am); a=math.cos(t*v*2*math.pi)
    k.setdefault('mi',(-30+a*70,-215)); k.setdefault('md',(30-a*70,-215)); figura(c,x,y+b,s,pi=(pi[0],pi[1]-b),pd=(pd[0],pd[1]-b),**k)
def zoom(c,k,x=540,y=960): c.translate(x,y); c.scale(k,k); c.translate(-x,-y)
def dedo(c,txt,x,y,tam,k,rot=0,col=INK,b=22):
    if k>0:
        with Caja(c,x,y,k,rot): texto(c,txt,0,0,tam,col,b)
def habla(b,t):
    """Boca oficial (M A E O U) segun la palabra que suena."""
    for a,z,w in P[b]['pal']:
        if a<=t<z:
            L=[q for q in lim(w)]; q=L[min(len(L)-1,int((t-a)/(z-a)*len(L)))]; q=dict(zip('áéíóú','aeiou')).get(q,q)
            return {'a':('A',.85),'e':('E',.8),'i':('E',.6),'o':('O',.85),'u':('U',.8),'y':('E',.5)}.get(q,('M',.4))
def pie_charco(c,t,ini,yo=0,gota=True):
    """Primer plano: pierna que pisa el charco y zapato roto que se llena."""
    ciudad(c,0,900); rect(c,-20,900,1120,1100,0,(.955,.955,.96),8)
    golpe=ini+.42; q=t-golpe
    charco(c,560,1390,430,t,(golpe,golpe+.35,golpe+1.6,golpe+2.6)); y=lerp(900,1390,ease((t-ini)/.42)) if q<0 else 1390+10*math.exp(-q*5)*math.sin(q*22)
    x=lerp(300,540,ease((t-ini)/.42)); oficial.pierna(c,x,y,2.15,1500,True); salpica(c,x+60,1370,q/.8,13,1.15)
    return golpe,x,y
def b0(c,t):
    a=T(0,'el'); b=T(0,'y')
    if t<b-.1:
        zoom(c,1+.05*t+rampa(t,a,b)*.16,700,1300); g,x,y=pie_charco(c,t,.12)
        if t>a:
            for k in range(6):
                q=((t-a)*1.1+k/6)%1; xx=lerp(1010,x+262,q); yy=lerp(1420,1300,q)-60*math.sin(q*math.pi); elip(c,xx,yy,13,17,AZUL,5)
            for k in range(3):
                r=((t-a)*1.4+k/3)%1; linea(c,[(x+300+90*(1-r),1300-40+k*40),(x+275+60*(1-r),1300-30+k*30)],8,AZUL)
    else:
        q=t-b; zoom(c,1+.09*q); c.set_source_rgb(.955,.955,.96); c.paint()
        for k in range(5): linea(c,[(-100+k*330,300),(-420+k*330,1700)],6,G2)
        elip(c,540,1010,500,330,AZUL,10)
        for k in range(3):
            r=(q*.5+k/3)%1; elip(c,540,1010,160+320*r,(160+320*r)*.62,None,6*(1-r)+1,(.8,.92,1))
        billete(c,540+14*math.sin(q*2),1000+16*math.sin(q*2.6),620*max(.01,pop(t,b+.15,.4)),-.12+.05*math.sin(q*1.9))
def b1(c,t):
    q=t-CORTE[1]; zoom(c,1+.012*q,540,1000); ciudad(c,60,S); k=T(1,'alcanza')
    alza=rampa(t,CORTE[1]+.1,CORTE[1]+.7); duda=t>k; h=(lerp(-125,-168,alza),lerp(-180,-240,alza)+4*math.sin(q*3))
    figura(c,550,S,1.5,1,'tom',(-.6,.1) if not duda else (-.2+.7*math.sin((t-k)*2.4),-.2),0,'risa' if not duda else 'seria',mi=h,md=None if not duda else (52,-318),billete=True)
    cartel(c,905,1385,310,180,['Tom','20 años'],68,-.05,0,k=pop(t,T(1,'tom')-.05)); 
    if duda:
        for n,(x,r) in enumerate(((190,-.2),(900,.2))): dedo(c,'?',x,640+12*math.sin(t*3+n),230,pop(t,k+.1+n*.18),r,INK,0)
    if t>T(1,'una'): dedo(c,'1 sola cosa',540,330,130,pop(t,T(1,'una')),-.04,ROJO)
def b2(c,t):
    a=T(2,'en'); o=T(2,'oferta'); s=T(2,'solo')
    if t<a-.05:
        q=t-CORTE[2]; ciudad(c,60,1700); k=rampa(t,CORTE[2]+.15,CORTE[2]+.7)
        figura(c,540,2010,2.6,1,'tom',(.5*k,lerp(.8,-.7,k)),-.3,'seria' if k<.7 else 'o',par(t),cab=lerp(.08,-.08,k))
    elif t<o-.1:
        q=t-a; zoom(c,1+.045*q,470,1000); ciudad(c,300,S+60); tienda(c,560,S+60,1.35)
        figura(c,225,S+190,1.15,1,'tom',(.9,-.35),-.4,'risa',par(t),mi=(-30,-300),md=(80,-330))
    else:
        q=t-o; c.set_source_rgb(1,.99,.95); c.paint(); 
        for k in range(16):
            an=k*math.pi/8+q*.08; poli(c,[(540,1050),(540+1500*math.cos(an),1050+1500*math.sin(an)),(540+1500*math.cos(an+.19),1050+1500*math.sin(an+.19))],(1,.95,.78),0)
        rect(c,190,1290,540,210,0,W,10); zapato(c,430,1290,2.0+.05*math.sin(q*4),ROJO,brillo=True)
        with Caja(c,540,560,pop(t,o),-.06+.02*math.sin(q*5)):
            rect(c,-330,-170,660,340,24,ROJO,13); texto(c,'OFERTA',0,-40,140,W); texto(c,'$20',0,130,185,AMA)
        if t>s: reloj(c,900,1230,115*max(.01,pop(t,s)),6,0); dedo(c,'¡Solo hoy!',235,880,92,pop(t,s),-.15,ROJO)
def julio_busca(c,x,y,s,t,flip=1):
    a=math.sin(t*2.2); figura(c,x,y,s,flip,'julio',(.5*a,.9),-.8,'triste',par(t,1),cad=-120,inc=46,mi=(20+34*a,-26),md=(118+34*a,-22),pi=(-70,0),pd=(46,0),cab=.12+.05*a)
def b3(c,t):
    p=T(3,'pero'); s=T(3,'su'); q=t-CORTE[3]
    if t<p:
        cam=q*760; ciudad(c,cam,S); camina(c,470,S,1.35,t,2.6,105,quien='tom',mira=(.8,0),ceja=0,boca='risa',inc=34,ojo=1,md=(128,-300+40*math.sin(t*16)),mi=(-128,-250-40*math.sin(t*16)))
        for k in range(4): y=620+k*150; x=(k*310-q*1700)%1300-150; linea(c,[(x,y),(x+170,y)],7,G3)
        tienda(c,1500-q*300,S,1.05)
    elif t<s-.05:
        z=t-p; zoom(c,1+.03*z,700,1200); ciudad(c,500,S); tienda(c,1050,S,.9)
        fr=clamp(z/.35); figura(c,250+26*(1-math.exp(-z*6)),S,1.2,1,'tom',(.8,.35),-.3,'o',1.0,inc=-20*(1-ease(z/.6)),mi=(-128,-270+60*ease(z)),md=(128,-270+60*ease(z)),manos=('open','open'))
        julio_busca(c,700,S+70,1.2,t); cartel(c,915,S+30,235,180,['Por favor,','una ayuda'],43,.06,13)
    else:
        z=t-s; zoom(c,1+.05*z,650,1000); ciudad(c,900,1500); cartel(c,540,1010,840,600,['Por favor,','una ayuda'],160,-.03,50)
        mano(c,170,1400,.8,0,CAFE)
def b4(c,t):
    d=T(4,'das'); ch=T(4,'chof'); d2=T(4,'das',2); c2=T(4,'chof',2); h=T(4,'hasta'); q=t-CORTE[4]
    if t<d-.1:
        ciudad(c,900,S+100); figura(c,540,S+120,1.35,1,'tom',(-.7,-.5),.2,'seria',par(t),md=(52,-318))
        k=pop(t,CORTE[4]+.15,.35); nube(c,560,400,420,250,k,(420,640,470,740))
        if k>.9: figura(c,440,610,.47,1,'otro',(.6,.2),0,'sonrie',md=(125,-250)); figura(c,680,610,.47,-1,'julio',(.5,0),-.2,'sonrie',md=(125,-250)); texto(c,'Alguien más...',560,275,64)
    elif t<h-.08:
        z=(rampa(t,ch-.45,ch)+rampa(t,c2-.45,c2)); ciudad(c,900+z*260,S-60)
        for i,g in enumerate((ch,c2)):
            salpica(c,640,1370,(t-g)/.7,11,1.0)
        def sub(g): return -150*math.sin(clamp((t-g+.45)/.45)*math.pi)
        for x0,izq in((330,True),(650,False)):
            y=1400+(sub(ch)+sub(c2))*(0 if izq else 1); oficial.pierna(c,x0,y,1.45,1700,not izq)
            if not izq: elip(c,x0+60,1420,190*clamp((t-ch)*4),24*clamp((t-ch)*4),AZUL,6)
        for g,x,r in((ch,360,-.12),(c2,720,.1)):
            if g<=t<g+1.25: dedo(c,'¡CHOF!',x,620,230,pop(t,g,.22),r,AZUL,30)
    else:
        z=t-h; zoom(c,1+.07*z,560,1200); c.set_source_rgb(.955,.955,.96); c.paint(); linea(c,[(0,1450),(1080,1450)],8)
        ox,oy,k=oficial.pierna(c,440,1450,3.3,1800,True); juez(c,ox,oy,k,1 if (z%1.6)>.12 else .12)
        dedo(c,'...',760,620,260,pop(t,T(4,'juzgando')),0,INK,0)
def juez(c,ox,oy,k,ab):
    with Caja(c,ox,oy,k):
        for x,y,s in((18,-24,-1),(43,-20,1)):
            elip(c,x,y,11,13*ab,W,2.2); elip(c,x-4,y-3*ab,4.6,6*ab,(.08,.04,.015),0); elip(c,x-5.5,y-6*ab,1.6,2.2*ab,W,0)
            linea(c,[(x-12,y-14-s*4),(x+12,y-14+s*4)][::1] if s<0 else [(x-12,y-11),(x+12,y-19)],4)
        curva(c,(24,2),(28,-4),(36,-4),(40,2),2.4)
def sentado(c,x,y,s,flip,quien,t,**k): figura(c,x,y,s,flip,quien,cad=-96,pi=(66,0),pd=(120,0),**k)
def banca(c,y): rect(c,-40,y-96*1.3,1160,170,0,G1,8); rect(c,-40,y+40,1160,900,0,(.955,.955,.96),8)
def b5(c,t):
    j=T(5,'julio'); h=T(5,'hoy'); u=T(5,'y'); te=T(5,'tenía'); q=t-CORTE[5]
    if t<te-.1:
        zoom(c,1+.008*q); ciudad(c,1200,S-60); banca(c,S); ll=ease(q/.6)
        sentado(c,lerp(100,250,ll),S-20*math.sin(ll*math.pi),1.3,1,'tom',t,mira=(.8,.1),ceja=-.4,boca='seria' if t<h else 'sonrie' if t<u else 'triste',ojo=par(t),mi=(-70,-120),md=(105,-125))
        sentado(c,800,S,1.3,-1,'julio',t,mira=(.5,.15) if t>j else (0,.8),ceja=-.6,boca='triste' if t<h else 'sonrie' if t<u else 'triste',ojo=par(t,1.3),mi=(40,-120),md=(90,-130))
        if t>j-.1 and t<h: dedo(c,'Julio',800,650,120,pop(t,j),-.05)
        if t>h:
            k=pop(t,h+.05,.35); nube(c,540,420,460,260,k,(700,650,760,730))
            if k>.9:
                if t<u:
                    figura(c,390,600,.52,1,'tom',(.4,.2),0,'risa',mi=(-120,-470),md=(120,-470)) if False else nina(c,390,600,.58,t)
                    pastel(c,690,570,t)
                else: autobus(c,480,560,.5,t,1); reloj(c,820,430,95,6,0)
    else:
        l=T(5,'lo'); z=t-te; zoom(c,1+.022*z,540,1000); ciudad(c,1500,1750)
        figura(c,540,2010,2.5,1,'julio',(0,.15) if t<l else (-.4+.8*rampa(t,l,l+1),.8),-1,'triste' if int(t*7)%2 else 'o' if t<T(5,'pasaje',1,True) or l<t<T(5,'mañana',1,True) else 'triste',par(t),cab=.03*math.sin(z*1.5))
        if t<l: 
            k=pop(t,T(5,'pasaje')); 
            if k>0: nube(c,760,330,270,170,k); (k>.9 and autobus(c,770,410,.42,t,0))
        else: dedo(c,'?',905,480,260,pop(t,l),.15,INK,0)
def nina(c,x,y,s,t):
    b=-12*abs(math.sin(t*5))
    with Caja(c,x,y+b,s):
        tubo(c,[(-24,-120),(-26,-10)],22); tubo(c,[(24,-120),(26,-10)],22); tubo(c,[(-30,-250),(-100,-330)],22); tubo(c,[(30,-250),(100,-330)],22)
        poli(c,[(-34,-275),(34,-275),(84,-105),(-84,-105)],ROJO,8)
        for k in(-1,1): elip(c,k*118,-420,40,58,G4,8)
        elip(c,0,-370,100,98,W,9); 
        with Caja(c,0,-370,.88): cara(c,(0,0),0,'risa',1)
        c.new_path(); c.arc(0,-370,102,math.pi*1.04,math.pi*1.96); c.curve_to(50,-420,-50,-420,-101,-380); pinta(c,G4,8)
def pastel(c,x,y,t):
    rect(c,x-110,y-90,220,90,12,W,8); rect(c,x-110,y-94,220,34,14,ROJO,7)
    for k in(-1,0,1): rect(c,x+k*56-7,y-146,14,52,0,AMA,5); elip(c,x+k*56,y-162+2*math.sin(t*12+k),8,14,ESTR,4)
def b6(c,t):
    e=T(6,'en'); m=T(6,'miras',2); l=T(6,'la')
    c.set_source_rgb(.965,.965,.97); c.paint()
    if t<m-.05:
        q=t-CORTE[6]; k=rampa(t,e,e+1.0); zoom(c,1+1.0*k,lerp(540,900,k),lerp(960,790,k)); billete(c,560,960,740,-.04,brillo=t if t>e+.7 else 0); mano(c,240,1210,.9,0)
    elif t<l-.05:
        z=t-m; zoom(c,1+.35*rampa(t,m+.2,l),800,800); cartel(c,540,960,860,620,['Por favor,','una ayuda'],165,-.03,54)
    else:
        z=t-l; g=1+.02*z; zoom(c,g); poli(c,[(-10,-10),(1090,-10),(1090,860),(-10,1060)],VERDE,0); poli(c,[(-10,1060),(1090,860),(1090,1930),(-10,1930)],MAD,0); linea(c,[(-10,1060),(1090,860)],16)
        texto(c,'20',215,420,260,(.3,.5,.28)); 
        for y,d in((520,0),(1320,.18)): estrella(c,640,y,210*max(.01,pop(t,l+d)),1,40)
        if t>T(6,'misma'): dedo(c,'=',300,1040,300,pop(t,T(6,'misma')),0,INK,26)
def b7(c,t):
    v=T(7,'el'); a=T(7,'el',2); q=t-CORTE[7]
    if t<v-.05:
        c.set_source_rgb(1,1,1); c.paint(); sac=5*math.sin(q*50)*math.exp(-((q*2)%1)*7); reloj(c,540+sac,930,390,5,58); dedo(c,'5:58',540,460,210,pop(t,CORTE[7]+.1),0,ROJO)
    elif t<a-.05: zoom(c,1+.03*(t-v),540,1000); ciudad(c,1500,S+80); tienda(c,540,S+80,1.45,persiana=.08+.42*rampa(t,T(7,'bajar'),a+.2),vendedor=False)
    else: zoom(c,1+.03*(t-a)); ciudad(c,2100,S+40); autobus(c,560,S+80,1.12,t,rampa(t,T(7,'enciende'),T(7,'enciende')+.2)); dedo(c,'¡BRRRUM!',540,560,170,pop(t,T(7,'enciende')),-.05)
def b8(c,t):
    z1=T(8,'miras'); j=T(8,'miras',2); ab=T(8,'y'); cr=T(8,'creo'); lp=T(8,'la',2); su=T(8,'julio',2)
    if t<z1-.05:
        q=t-CORTE[8]; c.set_source_rgb(.965,.965,.97); c.paint(); sh=4*math.sin(t*45)*rampa(t,CORTE[8]+.3,CORTE[8]+.7); zoom(c,1+.1*q); billete(c,640+sh,930,600*(1-.1*rampa(t,CORTE[8]+.2,CORTE[8]+.6)),-.1); mano(c,430+sh,1080,1.15,0)
    elif t<j-.05: zoom(c,1+.09*(t-z1)); c.set_source_rgb(1,.97,.88); c.paint(); rect(c,250,1240,580,900,0,W,10); zapato(c,520,1240,2.5,ROJO,brillo=True); h=lambda:0; rect(c,-20,-20,1120,420+160*(t-z1),0,G2,10); [linea(c,[(0,40+k*70),(1080,40+k*70)],5,G3) for k in range(5)]
    elif t<ab-.05: zoom(c,1+.09*(t-j)); ciudad(c,1500,1750); figura(c,540,2010,2.5,1,'julio',(-.2,.1),-1,'triste',par(t,.6))
    elif t<cr-.08:
        q=t-ab; c.set_source_rgb(.965,.965,.97); c.paint(); k=rampa(t,T(8,'abres'),T(8,'mano')+.2); zoom(c,1+.05*q); f=lambda:billete(c,lerp(620,600,k),lerp(950,880,k),lerp(540,600,k),lerp(-.1,-.04,k)); k>.35 or f(); mano(c,430,1080,1.15,k); k>.35 and f()
    elif t<lp-.08:
        q=t-cr; zoom(c,1+.02*q,540,1050); ciudad(c,1200,S); g=rampa(t,cr+.9,cr+1.7); hx=112
        figura(c,290,S,1.3,1,'tom',(.8,0),-.35,'sonrie',habla=habla(8,t),md=(hx+20,-300))
        figura(c,800,S,1.3,-1,'julio',(.7,.2),-.2 if q<.8 else -.7,'o' if g<.8 else 'sonrie',1.0 if g<.8 else par(t),md=(lerp(88,145,g),lerp(-200,-300,g)),mi=(-88,-200) if g<.8 else (10,-300))
        billete(c,540,935,210,-.05,True,t if g>.5 else 0); mano_f(c,290+1.3*(hx+20),S-1.3*300)
    elif t<su-.08: z=t-lp; ciudad(c,1500,S+80); k=rampa(t,lp+.1,T(8,'cierra')+.25); sac=9*math.exp(-max(0,t-T(8,'cierra')-.25)*9)*(t>T(8,'cierra')+.25); tienda(c,540+sac,S+80,1.45,persiana=lerp(.5,1,k)); cartel(c,540,900,400,170,['CERRADO'],88,.04,0,W,ROJO,pop(t,T(8,'cierra')+.3))
    else:
        z=t-su; k=rampa(t,su+.1,su+1.22); ciudad(c,2100,S+40); autobus(c,420,S+80,1.12,t,1)
        if k<1: camina(c,lerp(1010,795,k),lerp(S+90,S+20,k),1.02*(1-.12*k),t,2.2,45,flip=-1,quien='julio',mira=(.3,0),ceja=-.2,boca='sonrie')
        else: pass
def mano_f(c,x,y):
    with Caja(c,x,y,1.09): oficial.oficial(c,'hand',0,0,'fist',0)
def b9(c,t):
    p=T(9,'pisas'); a=T(9,'el'); pe=T(9,'pero'); e=T(9,'estrella'); y=T(9,'y'); so=T(9,'sonríes'); q=t-CORTE[9]
    if t<p-.1: ciudad(c,60,S); figura(c,540,S,1.5,1,'tom',(.2,-.8),-.3,'triste',par(t),cab=-.06); lluvia(c,t,clamp(q*2))
    elif t<pe-.08:
        zoom(c,1+.02*(t-p)+rampa(t,a,a+1.4)*.14,700,1300); g,x,yy=pie_charco(c,t,p-.05)
        if t>a:
            for k in range(6):
                r=((t-a)*1.1+k/6)%1; elip(c,lerp(1010,x+262,r),lerp(1420,1300,r)-60*math.sin(r*math.pi),13,17,AZUL,5)
        lluvia(c,t,.7)
    elif t<y-.08:
        z=t-pe; zoom(c,1+.025*z); c.set_source_rgb(*AMA); c.paint(); linea(c,[(0,1530),(1080,1530)],60,W); rect(c,110,360,860,1010,70,(.88,.95,1),16)
        c.save(); rect(c,118,368,844,994,64,None,0); c.new_path(); c.rectangle(124,374,832,982); c.clip()
        d=rampa(t,T(9,'dibuja')-.1,e+.35); r=135; n=d*5; i=min(4,int(n)); f=n-i; V=lambda k:(800+r*math.sin(k*4*math.pi/5),720-r*math.cos(k*4*math.pi/5)); A,B=V(i),V(i+1); px,py=lerp(A[0],B[0],f),lerp(A[1],B[1],f)
        X,Y,K=335,1760,1.85; dib=0<d<1
        figura(c,X,Y,K,1,'julio',(.6,-.1),-.2,'sonrie',par(t),md=((px-X)/K,(py-Y)/K+20) if t>T(9,'julio') and d<1 else (100,-200))
        elip(c,800,720,155*clamp((t-pe)*1.5),175*clamp((t-pe)*1.5),(.97,.985,1),0); estrella(c,800,720,r,d,22)
        if dib: elip(c,px,py+18,26,26,W,8)
        c.restore(); rect(c,110,360,860,1010,70,None,16); lluvia(c,t,.6)
    else:
        z=t-y; k=rampa(t,so-.25,so+.15); ciudad(c,60,1750); zoom(c,1+.012*z,540,900)
        figura(c,540,2090,2.45,1,'tom',(.5*(1-k),-.2),-.2,'sonrie' if k>.4 else 'triste',cierra=so+1.3<t<so+1.7); lluvia(c,t,.6*(1-.6*k)) 
        f=pop(t,so+.55,.35)
        if f>0:
            with Caja(c,540,300,f,-.03): rect(c,-450,-150,900,270,40,W,12); texto(c,'¿Tú qué',0,-30,112); texto(c,'habrías hecho?',0,85,112,ROJO)
ESC=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9]
def grupos():
    G=[]
    for p in P:
        g=[]
        for w in p['pal']:
            g.append(w); L=sum(len(x[2])+1 for x in g)
            if re.search(r'[.,:»]$',w[2]) or L>19: G.append(g); g=[]
        if g: G.append(g)
    return G
GR=grupos()
def subt(c,t):
    for i,g in enumerate(GR):
        fin=min(g[-1][1]+.35,GR[i+1][0][0]-.02 if i+1<len(GR) else 1e9)
        if g[0][0]-.05<=t<fin:
            c.select_font_face(FUENTE,0,1); tam=92; c.set_font_size(tam); txt=' '.join(x[2] for x in g); w=c.text_extents(txt).x_advance
            if w>980: tam*=980/w; c.set_font_size(tam)
            act=tuple([x for x in g if x[0]-.03<=t] [-1:] or [g[0]])[0]; act=tuple(act)
            esp=c.text_extents(' ').x_advance; ws=[c.text_extents(x[2]).x_advance for x in g]; x=540-(sum(ws)+esp*(len(g)-1))/2
            with Caja(c,540,1590,.92+.08*clamp((t-g[0][0]+.05)/.12)):
                for (a,z,s),wd in zip(g,ws):
                    texto(c,s,x-540,0,tam,INK,26,W,False); x+=wd+esp
                x=540-(sum(ws)+esp*(len(g)-1))/2
                for (a,z,s),wd in zip(g,ws): texto(c,s,x-540,0,tam,ROJO if (a,z,s)==act else INK,0,W,False); x+=wd+esp
            return
def cuadro(t):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,AN,AL); c=cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    oficial.reloj_t[0]=t+1; i=max(k for k in range(10) if t>=CORTE[k]-1e-6); c.save(); ESC[i](c,t); c.restore(); subt(c,t); return s
def tramo(a):
    n,ini,fin=a; f=f'{D}/tramo{n:02d}.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{AN}x{AL}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-threads','1','-pix_fmt','yuv420p',f],stdin=subprocess.PIPE)
    for k in range(ini,fin): s=cuadro(k/FPS); s.flush(); p.stdin.write(s.get_data())
    p.stdin.close(); assert p.wait()==0; return f
if __name__=='__main__':
    if sys.argv[2]=='t':
        ts=[float(x) for x in sys.argv[3:]]; n=len(ts); co=6; A=270; B=480; h=cairo.ImageSurface(cairo.FORMAT_RGB24,A*co,B*((n+co-1)//co)); c=cairo.Context(h)
        for i,t in enumerate(ts): c.save(); c.translate(i%co*A,i//co*B); c.scale(.25,.25); c.set_source_surface(cuadro(t)); c.paint(); c.restore()
        h.write_to_png(D+'/hoja.png')
    else:
        N=int(TOT*FPS); m=16; L=[(i,N*i//m,N*(i+1)//m) for i in range(m)]
        with Pool(4) as p: fs=p.map(tramo,L,chunksize=1)
        open(D+'/lista.txt','w').write(''.join(f"file '{f}'\n" for f in fs))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',D+'/lista.txt','-i',D+'/audio.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',D+'/tom-20-dolares.mp4'],check=True)
