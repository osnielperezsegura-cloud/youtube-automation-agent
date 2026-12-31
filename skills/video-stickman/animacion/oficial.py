"""Tom oficial en pycairo: repite los trazos de personajes/tom/tom.js (ver FICHA.md). No redibujar a mano."""
import json,math,os,re,subprocess,cairo
RUTA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','personajes','tom','pose.js')
_p={}; reloj_t=[1.0]
def _pide(fn,args,t):
    p=_p.get(os.getpid())
    if p is None: p=_p[os.getpid()]=subprocess.Popen(['node',RUTA],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    p.stdin.write(json.dumps({'fn':fn,'args':args,'T':t})+'\n'); p.stdin.flush(); return json.loads(p.stdout.readline())
def _color(s):
    if s[0]=='#':
        h=s[1:]; h=''.join(q*2 for q in h) if len(h)==3 else h; return tuple(int(h[k:k+2],16)/255 for k in(0,2,4))+(1,)
    r=[float(x) for x in re.findall(r'[\d.]+',s)]; return r[0]/255,r[1]/255,r[2]/255,(r[3] if len(r)>3 else 1)
def _ruta(c,p):
    c.new_path()
    for k,*a in p:
        if k=='M': c.move_to(*a)
        elif k=='L': c.line_to(*a)
        elif k=='C': c.curve_to(*a)
        elif k=='Z': c.close_path()
        elif a[2]>0 and a[3]>0: c.new_sub_path(); c.save(); c.translate(a[0],a[1]); c.rotate(a[4]); c.scale(a[2],a[3]); c.arc(0,0,1,0,2*math.pi); c.close_path(); c.restore()
CAP={'butt':0,'round':1,'square':2}; JOIN={'miter':0,'round':1,'bevel':2}
def oficial(c,fn,*args,t=None):
    st={'fillStyle':'#000','strokeStyle':'#000','lineWidth':1,'lineCap':'butt','lineJoin':'miter','font':'10px x'}; pila=[]; c.save()
    for k,*a in _pide(fn,list(args),reloj_t[0] if t is None else t):
        if k in st: st[k]=a[0]
        elif k=='save': c.save(); pila.append(dict(st))
        elif k=='restore': c.restore(); st=pila.pop()
        elif k in('translate','rotate','scale'): getattr(c,k)(*a)
        elif k=='clip': _ruta(c,a[0]); c.clip()
        elif k=='fill': _ruta(c,a[0]); c.set_source_rgba(*_color(st['fillStyle'])); c.fill()
        elif k=='stroke': _ruta(c,a[0]); c.set_source_rgba(*_color(st['strokeStyle'])); c.set_line_width(st['lineWidth']); c.set_line_cap(CAP[st['lineCap']]); c.set_line_join(JOIN[st['lineJoin']]); c.stroke()
        elif k=='fillRect': c.new_path(); c.rectangle(*a); c.set_source_rgba(*_color(st['fillStyle'])); c.fill()
        elif k=='fillText':
            z=float(re.search(r'([\d.]+)px',st['font'])[1]); c.select_font_face('DejaVu Sans',0,1); c.set_font_size(z); c.set_source_rgba(*_color(st['fillStyle'])); c.move_to(a[1]-c.text_extents(a[0]).x_advance/2,a[2]+z*.346); c.show_text(a[0])
    c.restore()
ANIMO={'risa':'smile','sonrie':'smile','o':'wow','triste':'sad','seria':'doubt'}
K=.842   # 778 unidades del modelo = 655 de las escenas
def tom(c,x,y,s=1,mira=(0,0),boca='sonrie',mi=None,md=None,pi=None,pd=None,cad=-205,inc=0,cab=0,billete=False,habla=None,cierra=False,manos=('fist','fist'),t=None):
    """Firma compatible con stick.figura; solo cambia pose y expresion."""
    e=lambda p:[p[0]/K,p[1]/K]
    sent=cad>-150; baja=190+cad/K if sent else 0
    o={'mood':ANIMO[boca],'lx':max(-1,min(1,mira[0]*1.2)),'nod':mira[1]*12,'tilt':cab,'bill':billete}
    L=e(mi) if mi else ([-200,-285] if billete else [-118,-205]); R=e(md) if md else [118,-205]
    o['L']=[L[0],L[1]-(baja if mi else 0),manos[0]]; o['R']=[R[0],R[1]-(baja if md else 0),manos[1]]
    if boca=='o': o.update(m='O',op=.75)
    if habla: o.update(m=habla[0],op=habla[1])
    if pi:
        a,b=e(pi),e(pd); o['piernas']=[]; o['pies']=[]
        for h,(fx,fy) in((-30,a),(30,b)):
            fy-=baja; q=(fx*1.05,-222) if sent else ((h+fx)/2+20,-112+fy*.6)
            o['piernas'].append(f'M{h} -190 Q{q[0]:.1f} {q[1]:.1f} {fx-2:.1f} {fy-28:.1f}'); o['pies'].append([fx,1,fy-14])
    tt=reloj_t[0] if t is None else t
    if cierra: tt=3.1*round(tt/3.1)+.05
    c.save(); c.translate(x,y); c.scale(s*K,s*K); c.translate(0,baja); c.rotate(inc/330); oficial(c,'tom',o,t=tt); c.restore()
def pierna(c,x,y,s,alto=1200,agujero=False,color=None):
    """Primer plano de la zapatilla oficial apoyada en y. Devuelve (ox,oy,k) para dibujar encima."""
    k=2.24*s; ox=x+20*s-24*k; oy=y-21*k; c.save(); c.translate(ox,oy); c.scale(k,k); oficial(c,'pierna',alto/k)
    if agujero:   # lo pide la historia: el zapato esta roto
        for rx,ry,col in((10,6.8,(.165,.08,.03)),(6,4.4,(1,.992,.973))):
            c.save(); c.translate(63 if rx>9 else 62,-1.5); c.rotate(.25); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*col); c.fill()
    c.restore(); return ox,oy,k
