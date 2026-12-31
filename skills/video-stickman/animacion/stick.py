"""Muñecos y objetos Stickman dibujados por codigo (pycairo).
Blanco y negro, trazo grueso, color solo en lo importante."""
import math, cairo, oficial
INK=(.165,.078,.031); W=(1,1,1); G1=(.935,.925,.955); G2=(.82,.8,.86); G3=(.6,.58,.66); G4=(.3,.3,.36); PIEL=(1,.992,.973); SOMBRA=(.788,.761,.847)
ROJO=(.88,.1,.12); AMA=(1,.82,.12); AZUL=(.24,.6,.95); VERDE=(.72,.86,.62); MAD=(.93,.74,.48); CAFE=(.6,.45,.33); ESTR=(.98,.55,.05)
FUENTE='Comic Neue'
def lerp(a,b,k): return a+(b-a)*k
def clamp(x,a=0,b=1): return max(a,min(b,x))
def ease(x): x=clamp(x); return x*x*(3-2*x)
def rampa(t,a,b): return ease((t-a)/(b-a)) if b>a else float(t>=a)
def pop(t,a,d=.28):
    x=clamp((t-a)/d); return 0 if x<=0 else 1+2.2*(x-1)**3+1.2*(x-1)**2
class Caja:
    """with Caja(c,x,y,s,rot): dibuja en coordenadas locales."""
    def __init__(s,c,x=0,y=0,k=1,rot=0,flip=1): s.c=c; s.a=(x,y,k,rot,flip)
    def __enter__(s):
        x,y,k,r,f=s.a; s.c.save(); s.c.translate(x,y); s.c.rotate(r); k=k or 1e-4; s.c.scale(k*f,k)
    def __exit__(s,*a): s.c.restore()
def pinta(c,fill=None,w=8,col=INK):
    if fill is not None: c.set_source_rgb(*fill); c.fill_preserve()
    if w: c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    else: c.new_path()
def poli(c,pts,fill=None,w=8,col=INK,cierra=True):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    if cierra: c.close_path()
    pinta(c,fill,w,col)
def elip(c,x,y,rx,ry,fill=None,w=8,col=INK,rot=0):
    c.new_path(); c.save(); c.translate(x,y); c.rotate(rot); c.scale(max(rx,.01),max(ry,.01)); c.arc(0,0,1,0,2*math.pi); c.restore(); pinta(c,fill,w,col)
def rect(c,x,y,w,h,r=0,fill=None,lw=8,col=INK):
    c.new_path()
    if r:
        for cx,cy,a in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)): c.arc(cx,cy,r,math.radians(a),math.radians(a+90))
        c.close_path()
    else: c.rectangle(x,y,w,h)
    pinta(c,fill,lw,col)
def linea(c,pts,w=8,col=INK): poli(c,pts,None,w,col,False)
def curva(c,p0,p1,p2,p3,w=8,col=INK): c.new_path(); c.move_to(*p0); c.curve_to(*p1,*p2,*p3); pinta(c,None,w,col)
def tubo(c,pts,w=26,fill=W,o=8):
    for ww,cc in((w+2*o,INK),(w,fill)): linea(c,pts,ww,cc)
def texto(c,s,x,y,tam,col=INK,borde=0,cborde=W,centro=True):
    c.select_font_face(FUENTE,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(tam)
    e=c.text_extents(s); c.new_path(); c.move_to(x-(e.x_advance/2 if centro else 0),y); c.text_path(s)
    if borde: c.set_source_rgb(*cborde); c.set_line_width(borde); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill(); return e.x_advance
def ik(a,b,l1,l2,dob):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or .01; m=min(d,l1+l2-.5); b=(a[0]+dx/d*m,a[1]+dy/d*m)
    k=clamp((l1*l1+m*m-l2*l2)/(2*l1*m),-1,1); an=math.atan2(dy,dx)+dob*math.acos(k)
    return (a[0]+l1*math.cos(an),a[1]+l1*math.sin(an)),b
PELO=[(-.97,.22),(-1.36,.12),(-1.03,-.2),(-1.4,-.5),(-.95,-.55),(-1.12,-1.02),(-.62,-.88),(-.5,-1.42),(-.12,-1.02),(.22,-1.55),(.42,-1.0),(.88,-1.28),(.82,-.8),(1.32,-.78),(1.02,-.38),(1.42,-.12),(1.02,.02),(1.16,.36),(.93,.2),(.84,-.3),(.52,-.18),(.4,-.52),(.08,-.2),(-.1,-.55),(-.4,-.16),(-.56,-.46),(-.84,-.02)]
def cara(c,mira=(0,0),ceja=0,boca='seria',ojo=1,R=115):
    mx,my=mira
    for s in(-1,1):
        ex=s*46+mx*16; ey=-2+my*8
        if ojo<=.12: curva(c,(ex-34,ey),(ex-16,ey+(14 if ojo>=0 else -26)),(ex+16,ey+(14 if ojo>=0 else -26)),(ex+34,ey),8); 
        else:
            elip(c,ex,ey,37,46*ojo,W,7); elip(c,ex+mx*17,ey+my*20*ojo,16,24*ojo,INK,0)
            elip(c,ex+mx*17+5,ey+my*20*ojo-9*ojo,5,6*ojo,W,0)
        # ceja: +1 enojo, -1 pena
        linea(c,[(ex-32,ey-60-s*ceja*13),(ex+32,ey-60+s*ceja*13)][::1],9)
    bx,by=mx*20,66+my*8
    if boca=='seria': curva(c,(bx-16,by+3),(bx-6,by-3),(bx+6,by-3),(bx+16,by+3),7)
    elif boca=='risa':
        c.new_path(); c.move_to(bx-36,by-10); c.curve_to(bx-20,by-2,bx+20,by-2,bx+36,by-10); c.curve_to(bx+30,by+40,bx-30,by+40,bx-36,by-10); pinta(c,INK,6); elip(c,bx,by+16,14,7,ROJO,0)
    elif boca=='sonrie': curva(c,(bx-32,by-8),(bx-16,by+16),(bx+16,by+16),(bx+32,by-8),8)
    elif boca=='triste': curva(c,(bx-24,by+12),(bx-12,by-8),(bx+12,by-8),(bx+24,by+12),8)
    elif boca=='o': elip(c,bx,by+5,13,18,INK,0)
def zapato(c,x=0,y=0,s=1,color=W,agujero=False,juez=0,flip=1,brillo=False,rot=0):
    """Bota deportiva inventada, sin marca. Apoya en y."""
    with Caja(c,x,y,s,rot,flip):
        c.new_path(); c.move_to(-95,-22); c.curve_to(-100,-90,-92,-140,-84,-175); c.line_to(0,-180); c.curve_to(4,-130,25,-100,70,-88); c.curve_to(125,-78,142,-60,140,-22); c.close_path(); pinta(c,color,8)
        if color==ROJO:
            c.new_path(); c.move_to(-60,-24); c.line_to(-45,-105); c.line_to(35,-82); c.line_to(75,-24); c.close_path(); pinta(c,W,6)
            poli(c,[(4,-88),(-32,-56),(-10,-54),(-22,-30),(24,-62),(0,-64)],AMA,5)
        elif not juez: linea(c,[(-60,-26),(-48,-85),(30,-70)],5,G3)
        for k in range(4): linea(c,[(2+k*18,-150+k*20),(-34+k*18,-138+k*20)],7)
        c.new_path(); c.move_to(58,-90); c.curve_to(120,-84,144,-60,140,-24); c.line_to(82,-24); c.curve_to(90,-55,75,-75,58,-90); pinta(c,color if color!=W else G1,7)
        rect(c,-102,-26,250,28,12,W,8)
        if agujero:
            elip(c,112,-42,25,17,INK,5); elip(c,108,-42,11,9,W,4)   # el dedo asoma
        if juez:
            for k in(-1,1):
                ex=-18+k*27; elip(c,ex,-88,24,27*juez,W,6); elip(c,ex-9,-96,9,11*juez,INK,0); linea(c,[(ex-24,-122+(10 if k>0 else -4)),(ex+24,-122+(-4 if k>0 else 10))],8)
            curva(c,(-34,-40),(-24,-52),(-8,-52),(0,-40),7)
        if brillo:
            for a in(-60,-35,-10): 
                r=math.radians(a); poli(c,[(165+60*math.cos(r)-150*0,-120+60*math.sin(r)),(165+115*math.cos(r-.09),-120+115*math.sin(r-.09)),(165+115*math.cos(r+.09),-120+115*math.sin(r+.09))],AMA,6)
def estrella(c,x,y,r,prog=1,w=None,col=ESTR,rot=0):
    """Estrella de un solo trazo, dibujada a mano; prog 0..1."""
    v=[(x+r*math.sin(rot+k*4*math.pi/5+.04*(k%2)),y-r*math.cos(rot+k*4*math.pi/5)) for k in range(6)]; n=prog*5
    if n<=0: return
    p=[v[0]]
    for k in range(5):
        if n>=k+1: p.append(v[k+1])
        else:
            f=n-k; p.append((lerp(v[k][0],v[k+1][0],f),lerp(v[k][1],v[k+1][1],f))); break
    linea(c,p,w or max(3,r*.2),col)
def billete(c,x,y,w,rot=0,estr=True,brillo=0):
    """Billete del modelo oficial (tom.js) con la estrella de la historia."""
    with Caja(c,x,y,w/210,rot):
        oficial.oficial(c,'bill',0,0,0)
        if brillo:
            r=27+3*math.sin(brillo*8); elip(c,72,-24,r,r,(1,.96,.7),0); estrella(c,72,-24,17,1,4.5)
def bola(c,x,y,rx,ry,fill,sombra,w=9):
    """Volumen suave igual al de Tom: sombra abajo a la izquierda."""
    c.save(); elip(c,x,y,rx,ry,None,0); c.new_path(); c.save(); c.translate(x,y); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore(); c.clip()
    elip(c,x,y,rx,ry,sombra,0); elip(c,x+rx*.2,y-ry*.16,rx,ry,fill,0); c.restore(); elip(c,x,y,rx,ry,None,w)
def figura(c,x,y,s=1,flip=1,quien='tom',mira=(0,0),ceja=0,boca='seria',ojo=1,mi=None,md=None,pi=None,pd=None,cad=-205,inc=0,cab=0,mojado=False,encima=None,**extra):
    """mi/md: manos; pi/pd: pies; cad: altura de cadera (pies en 0). encima(c): objeto bajo la mano cercana."""
    if quien=='tom': return oficial.tom(c,x,y,s,mira,boca,mi,md,pi,pd,cad,inc,cab,**extra)
    tom=quien!='julio'; ropa=W if tom else CAFE
    with Caja(c,x,y,s,0,flip):
        H=(0,cad); N=(inc,cad-168); mi=mi or (-88+inc*.6,cad+8); md=md or (88+inc*.6,cad+8); pi=pi or (-42,0); pd=pd or (42,0)
        if quien=='tom':   # mochila
            with Caja(c,N[0],N[1],1,inc/260): rect(c,-104,8,84,150,30,G4,8); rect(c,20,8,84,150,30,G4,8)
        def pierna(hx,p,d):
            r,f=ik((hx,H[1]),(p[0],p[1]-26),93,93,d); tubo(c,[(hx,H[1]),r,f],30,W if tom else G3)
            if tom:
                with Caja(c,f[0],f[1]+26,.42): zapato(c,8,0,1,G2,agujero=(p is pd))
            else:   # descalzo
                elip(c,f[0]+16,f[1]+14,36,15,W,7)
                for k in range(3): elip(c,f[0]+34+k*9,f[1]+8+k*3,6,6,W,4)
        def brazo(sx,h,d):
            S=(N[0]+sx,N[1]+34); l=max(88,math.hypot(h[0]-S[0],h[1]-S[1])/2+4); e,m=ik(S,h,l,l,d); tubo(c,[S,e,m],26,ropa if not tom else W); elip(c,m[0],m[1],23,23,W,7); return m
        pierna(-20,pi,-1 if pi[0]>=-60 else 1); brazo(-50,mi,1); pierna(20,pd,-1)
        c.new_path(); c.move_to(N[0]-54,N[1]+22); c.curve_to(N[0]-30,N[1]-2,N[0]+30,N[1]-2,N[0]+54,N[1]+22)
        b=46 if tom else 62; yb=H[1]+(18 if tom else 60)
        if cad>-150: yb=H[1]+22
        c.line_to(H[0]+b,yb); c.line_to(H[0]-b,yb); c.close_path(); pinta(c,ropa,8)
        if tom:
            if quien=='tom': linea(c,[(N[0]-38,N[1]+20),(N[0]-36+(-inc)*.5,N[1]+120)],16,G4); linea(c,[(N[0]+38,N[1]+20),(N[0]+36-inc*.5,N[1]+120)],16,G4)
            elip(c,N[0],N[1]+8,52,24,W,7); linea(c,[(N[0]-14,N[1]+28),(N[0]-16,N[1]+72)],5); linea(c,[(N[0]+14,N[1]+28),(N[0]+16,N[1]+64)],5)
        else:
            poli(c,[(N[0]+10,N[1]+92),(N[0]+42,N[1]+88),(N[0]+44,N[1]+120),(N[0]+14,N[1]+124)],MAD,4); elip(c,N[0],N[1]+8,50,20,G4,7)
        if encima: encima(c)
        brazo(50,md,-1)
        with Caja(c,N[0]+inc*.25,N[1]-108,1,cab):
            bola(c,0,0,115,112,PIEL,SOMBRA); cara(c,mira,ceja,boca,ojo)
            if quien=='otro': pass
            elif tom:
                P=[(px*115,py*112) for px,py in PELO]; poli(c,P,W,9)
                if mojado: 
                    for k,(px,py) in enumerate([(-120,60),(118,72)]): elip(c,px,py,7,13,AZUL,3)
            else:
                mx=mira[0]*16
                c.new_path(); c.move_to(-104,22); c.curve_to(-70,48,-50,40,mx-30,46); c.curve_to(mx-10,38,mx+10,38,mx+30,46); c.curve_to(50,40,70,48,104,22)
                for px,py in[(104,80),(78,98),(70,140),(38,132),(8,168),(-26,134),(-62,142),(-74,100),(-104,82)]: c.line_to(px,py)
                c.close_path(); pinta(c,G2,8)
                b=(mx,72); 
                if boca=='triste': curva(c,(b[0]-18,b[1]+8),(b[0]-8,b[1]-6),(b[0]+8,b[1]-6),(b[0]+18,b[1]+8),7)
                elif boca in('sonrie','risa'): curva(c,(b[0]-26,b[1]-4),(b[0]-12,b[1]+16),(b[0]+12,b[1]+16),(b[0]+26,b[1]-4),8)
                elif boca=='o': elip(c,b[0],b[1]+4,11,15,INK,0)
                else: linea(c,[(b[0]-14,b[1]),(b[0]+14,b[1])],7)
                c.new_path(); c.move_to(-112,-46); c.curve_to(-112,-150,-50,-172,0,-172); c.curve_to(50,-172,112,-150,112,-46); c.close_path(); pinta(c,G3,9)
                rect(c,-122,-84,244,46,18,G4,8)
                for k in range(-4,5): linea(c,[(k*25,-78),(k*25,-46)],4,INK)
def nube(c,x,y,rx,ry,k=1,cola=None):
    """Nube de pensamiento; devuelve nada, el contenido se dibuja encima."""
    if k<=0: return
    with Caja(c,x,y,k):
        n=11
        for w,f in((None,INK),(1,W)):
            for i in range(n):
                a=2*math.pi*i/n; r=min(rx,ry)*.36; elip(c,math.cos(a)*(rx-r*.55),math.sin(a)*(ry-r*.55),r+(9 if w is None else 0),r+(9 if w is None else 0),f,0)
            elip(c,0,0,rx*.86,ry*.86,f,0)
    if cola and k>.6:
        for f,r in((.35,24),(.7,15)): elip(c,lerp(cola[0],cola[2],f),lerp(cola[1],cola[3],f),r,r,W,7)
def cartel(c,x,y,w,h,lineas,tam,rot=0,estr=0,fill=MAD,col=INK,k=1):
    if k<=0: return
    with Caja(c,x,y,k,rot):
        poli(c,[(-w/2,-h/2+6),(-w/6,-h/2),(w/2-8,-h/2+4),(w/2,h/2-10),(w/5,h/2),(-w/2+8,h/2-4)],fill,10)
        n=len(lineas)
        for i,l in enumerate(lineas): texto(c,l,0,(i-(n-1)/2)*tam*1.12+tam*.32,tam,col)
        if estr: estrella(c,w/2-estr*1.7,-h/2+estr*1.7,estr)
def charco(c,x,y,rx,t,ondas=()):
    elip(c,x,y,rx,rx*.2,AZUL,8); elip(c,x-rx*.3,y-rx*.05,rx*.3,rx*.03,(.75,.9,1),0)
    for t0 in ondas:
        q=(t-t0)/.9
        if 0<q<1: elip(c,x,y,rx*.25+rx*.7*q,(rx*.25+rx*.7*q)*.2,None,5*(1-q)+1,W)
def salpica(c,x,y,q,n=11,f=1):
    if not 0<q<1: return
    for i in range(n):
        a=math.radians(-160+140*i/(n-1)); v=(300+90*math.sin(i*7))*f; px=x+math.cos(a)*(150*f+v*q); py=y+math.sin(a)*(30+v*1.5*q)+620*f*q*q
        elip(c,px,py,13*(1-q*.5),18*(1-q*.5),AZUL,5)
def arbol(c,x,y,s=1):
    with Caja(c,x,y,s):
        rect(c,-14,-230,28,230,0,G3,6,G4)
        for dx,dy,r in((-70,-260,75),(70,-260,75),(0,-330,95)): elip(c,dx,dy,r,r*.85,G2,6,G3)
        elip(c,0,-275,95,65,G2,0)
def ciudad(c,cam,suelo,t=0):
    """Calle gris y clara con paralaje."""
    c.set_source_rgb(.985,.985,.985); c.paint()
    for capa,(v,col,ln) in enumerate(((.25,(.945,.945,.95),(.86,.86,.88)),(.5,G1,(.76,.76,.79)))):
        for k in range(-2,9):
            i=k+int(cam*v//330); x=i*330-cam*v; h=(620,830,700,930,560)[(i+capa*2)%5]*(1-.18*capa)
            rect(c,x,suelo-h,318,h,0,col,5,ln)
            for a in range(3):
                for b in range(int(h//150)): rect(c,x+38+a*92,suelo-h+40+b*140,54,78,0,(.985,.985,.99),4,ln)
    for k in range(-1,4):
        i=k+int(cam*.8//560); arbol(c,i*560-cam*.8+120,suelo,.95)
    c.rectangle(-50,suelo,1180,1200); c.set_source_rgb(.955,.955,.96); c.fill(); linea(c,[(-20,suelo),(1100,suelo)],8)
    linea(c,[(-20,suelo+150),(1100,suelo+150)],6,G3); 
    for k in range(-1,7): x=k*220-(cam%220); linea(c,[(x+60,suelo),(x,suelo+150)],4,G2)
def tienda(c,x,suelo,s=1,persiana=0,hora=None,vendedor=False):
    with Caja(c,x,suelo,s):
        rect(c,-330,-800,660,800,0,W,9); texto(c,'ZAPATERÍA',0,-715,82)
        for k in range(7):
            xx=-350+k*100; c.new_path(); c.move_to(xx,-680); c.line_to(xx+100,-680); c.line_to(xx+100,-600); c.arc(xx+50,-600,50,0,math.pi); c.close_path(); pinta(c,G4 if k%2 else W,7)
        rect(c,-290,-530,360,400,0,(.97,.98,1),8); rect(c,110,-530,180,530,0,G2,8); elip(c,140,-260,11,11,INK,0)
        rect(c,-190,-230,170,100,0,G2,7); zapato(c,-110,-232,.95,ROJO)
        with Caja(c,-190,-455,.8,-.06): rect(c,-85,-56,230,112,8,ROJO,8); texto(c,'OFERTA $20',30,16,40,AMA)
        if vendedor:
            with Caja(c,200,-90,1): figura(c,0,90,.72,1,'tom',(-.3,.3),0,'seria',1,mi=(-60,-470),md=(60,-470))
        if persiana>0:
            h=540*persiana; c.save(); c.rectangle(-300,-545,600,h); c.clip(); rect(c,-300,-545,600,h,0,G2,8)
            for k in range(int(h//44)+1): linea(c,[(-300,-545+h-k*44),(300,-545+h-k*44)],5,G3)
            c.restore(); rect(c,-304,-545+h-16,608,24,6,G4,8)
def autobus(c,x,suelo,s=1,t=0,motor=0,dentro=None):
    ty=math.sin(t*40)*4*motor
    with Caja(c,x,suelo+ty,s):
        rect(c,-420,-470,840,410,46,AMA,10); rect(c,-420,-190,840,34,0,W,7)
        for k in range(4): rect(c,-380+k*160,-420,136,190,14,(.9,.96,1),8)
        rect(c,270,-420,120,360,12,(.9,.96,1),8); linea(c,[(330,-420),(330,-60)],6)
        if dentro is not None:
            c.save(); rect(c,-220,-420,136,190,14,None,0); c.rectangle(-216,-416,128,182); c.clip(); figura(c,-150,lerp(80,0,1),.5,1,'julio',(.2,.2),-.2,dentro); c.restore(); rect(c,-220,-420,136,190,14,None,8)
        for wx in(-250,220): elip(c,wx,-55,68,68,G4,10); elip(c,wx,-55,26,26,W,7)
        texto(c,'ÚLTIMO',-60,-95,50)
        if motor:
            for k in range(4):
                q=(t*1.3+k/4)%1; elip(c,-450-150*q,-60-60*q,18+40*q,18+36*q,G1,5,G3)
def reloj(c,x,y,r,h,m):
    elip(c,x,y,r,r,W,r*.07)
    for k in range(12):
        a=k*math.pi/6; linea(c,[(x+r*.8*math.sin(a),y-r*.8*math.cos(a)),(x+r*.9*math.sin(a),y-r*.9*math.cos(a))],r*.045)
    a=(h%12+m/60)*math.pi/6; linea(c,[(x,y),(x+r*.5*math.sin(a),y-r*.5*math.cos(a))],r*.09)
    a=m*math.pi/30; linea(c,[(x,y),(x+r*.75*math.sin(a),y-r*.75*math.cos(a))],r*.065,ROJO); elip(c,x,y,r*.07,r*.07,INK,0)
def lluvia(c,t,k=1):
    for i in range(int(70*k)):
        x=(i*197.3)%1180-40; y=((i*331.7)+t*1900*(.8+.4*((i*13)%10)/10))%2000-60; linea(c,[(x,y),(x-10,y+46)],5,(.55,.78,.97))
def mano(c,x,y,s=1,abre=0,manga=(.169,.173,.22)):
    """Primer plano de la mano oficial: abre 0 puno, 1 abierta."""
    with Caja(c,x,y,s):
        tubo(c,[(-560,200),(0,0)],112,PIEL,16); tubo(c,[(-560,200),(-190,68)],150,manga,16)
        c.scale(4.06,4.06); oficial.oficial(c,'hand',0,0,'open' if abre>.35 else 'fist',-.12)
