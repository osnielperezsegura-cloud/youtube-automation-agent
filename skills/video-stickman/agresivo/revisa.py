"""Mide caras y rotulos de cada toma y recoloca lo que se tapa o se corta. Uso: python3 revisa.py CARPETA HISTORIA [arregla]
Sin 'arregla' solo informa. Con 'arregla' escribe la tabla AJ (primera linea de historias/NOMBRE/tomas.js)."""
import sys,json,re,os,subprocess
from concurrent.futures import ProcessPoolExecutor
D,H=sys.argv[1:3]; AQUI=os.path.dirname(os.path.abspath(__file__)); TJ=f'{AQUI}/historias/{H}/tomas.js'
import hacer
def mide(ts):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br,pg=hacer.abre(p); r=[pg.evaluate('t=>{window.MIDE={c:[],t:[]};draw(t);return MIDE}',t) for _,t in ts]; br.close(); return [(i,t,x) for (i,t),x in zip(ts,r)]
def todo():
    P=json.load(open(D+'/P.json')); T=P['tomas']; pts=[]
    for i,s in enumerate(T):
        e=T[i+1]['t'] if i+1<len(T) else P['END']; d=e-s['t']; pts+=[(s['id'],s['t']+d*q) for q in (.4,.55,.7,.82,.95) if d*q>.3]
    with ProcessPoolExecutor(4) as ex: r=sum(ex.map(mide,[pts[k::4] for k in range(4)]),[])
    M={}
    for i,t,x in sorted(r,key=lambda v:v[1]): M.setdefault(i,[]).append(x)
    return M
cruza=lambda a,b,m=0:min(a[2],b[2])-max(a[0],b[0])>-m and min(a[3],b[3])-max(a[1],b[1])>-m
RELOJ=[1570,40,1830,190]
def fallos(M,hud):
    F=[]
    for i,L in M.items():
        for x in L:
            for c in x['c']:
                if c[2]<60 or c[0]>1860: continue
                if c[4]<-15: F.append((i,'cabeza cortada',round(c[4])))
                if c[3]>925: F.append((i,'subtitulo en cara',round(c[3])))
                for n,*b in x['t']:
                    if cruza(b,c,-12): F.append((i,'rotulo en cara',n))
            for n,*b in x['t']:
                if b[0]<0 or b[2]>1920 or b[1]<0 or b[3]>905: F.append((i,'rotulo fuera',n,[round(v) for v in b]))
                if i in hud and cruza(b,RELOJ): F.append((i,'rotulo en reloj',n))
                for m,*q in x['t']:
                    if m>n and cruza(b,q,-25): F.append((i,'rotulos se pisan',n,m))
    return list(dict.fromkeys((f[0],f[1],str(f[2:3])) for f in F))
def escribe(AJ):
    s=open(TJ).read(); assert s.startswith('const AJ='); open(TJ,'w').write('const AJ='+json.dumps(AJ,separators=(',',':'))+';\n'+s.split('\n',1)[1])
    subprocess.run([sys.executable,AQUI+'/hacer.py',D,H,'guion'],check=True)
def camara(M,AJ,abiertas):
    for i,L in M.items():
        C=[c for x in L for c in x['c'] if c[2]>60 and c[0]<1860]
        if not C or min(c[3] for c in C)<0 or max(c[1] for c in C)>1080: continue  # entra o sale de cuadro a proposito
        a=AJ.setdefault(i,{}); top=min(c[4] for c in C); bot=max(c[3] for c in C)
        if i in abiertas:
            if top<20: a['z']=round(a.get('z',1)*max(.6,(905-30)/(905-top)),3)
        elif bot>890: a['h']=round(a.get('h',0)-min(bot-885,max(0,top-15)))
        elif top<0: a['h']=round(a.get('h',0)+min(20-top,max(0,885-bot)))
        if not a: AJ.pop(i)
def rotulos(M,AJ,hud):
    for i,L in M.items():
        N={}
        for x in L:
            C=[c[:4] for c in x['c']]+([RELOJ] if i in hud else [])
            for n,*b in x['t']: N.setdefault(n,[]).append((b,C))
        if not N: continue
        t=AJ.get(i,{}).get('t',{}); hechos=[]
        def mueve(b,dx,dy,e):
            cx,cy=(b[0]+b[2])/2+dx,(b[1]+b[3])/2+dy; w,h=(b[2]-b[0])/2*e,(b[3]-b[1])/2*e; return [cx-w,cy-h,cx+w,cy+h]
        def vale(n,dx,dy,e,otros):
            for b,C in N[n]:
                q=mueve(b,dx,dy,e)
                if q[0]<25 or q[2]>1895 or q[1]<22 or q[3]>880 or any(cruza(q,c,0) for c in C) or any(cruza(q,o,-15) for o in otros): return False
            return True
        for n in sorted(N,key=int):
            if n in map(int,t) or str(n) in t: pass
            best=None
            for e in (1,.9,.8,.7,.6,.5,.42):
                for dx in range(-1400,1401,40):
                    for dy in range(-700,701,20):
                        c=abs(dx)+1.3*abs(dy)+1500*(1-e)
                        if (best is None or c<best[0]) and vale(n,dx,dy,e,hechos): best=(c,dx,dy,e)
            if best is None: print('SIN SITIO',i,n); best=(0,0,0,1)
            _,dx,dy,e=best; hechos.append(mueve(N[n][-1][0],dx,dy,e))
            if (dx,dy,e)!=(0,0,1):
                v=t.get(str(n),[0,0,1]); t[str(n)]=[v[0]+dx,v[1]+dy,round(v[2]*e,3)]
        if t: AJ.setdefault(i,{})['t']=t
if __name__=='__main__':
    src=open(TJ).read(); AJ=json.loads(src.split('\n',1)[0][9:-1])
    abiertas={m for m,c in re.findall(r"^SC\.(\w+)=(.*)$",src,re.M) if re.search(r'\b(es|esc|sala|calleN|enCajon)\(',c)}
    P=json.load(open(D+'/P.json')); ids=[s['id'] for s in P['tomas']]; hud=set(ids[ids.index('reloj7')+1:ids.index('gente8')]) if 'reloj7' in ids else set()
    if 'arregla' in sys.argv:
        for _ in range(2): camara(todo(),AJ,abiertas); escribe(AJ)
        rotulos(todo(),AJ,hud); escribe(AJ)
    F=fallos(todo(),hud); print(len(F),'avisos'); [print(*f) for f in F]
