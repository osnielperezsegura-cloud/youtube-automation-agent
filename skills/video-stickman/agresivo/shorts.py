"""Shorts 1080x1920 desde un video largo ya hecho con hacer.py. Uso: python3 shorts.py CARPETA HISTORIA hoja|full [NOMBRE...]
Config en historias/HISTORIA/shorts.py; montaje en vertical.js. Reutiliza la voz grabada: no gasta creditos."""
import sys,os,json,subprocess,base64,importlib.util
H0,D0=sys.argv[2],os.path.abspath(sys.argv[1]); import hacer as h, numpy as np, sintes, wave
from concurrent.futures import ProcessPoolExecutor
sp=importlib.util.spec_from_file_location('cfg',f'{h.AQUI}/historias/{H0}/shorts.py'); cfg=importlib.util.module_from_spec(sp); sp.loader.exec_module(cfg); SH=cfg.SHORTS
TK=os.environ.get('RED')=='tiktok' # RED=tiktok: el cartel manda a YouTube y sube un poco; salida en shorts_tiktok/
if TK:
    for q in SH.values(): q['aviso'].update(txt='HISTORIA COMPLETA EN YOUTUBE',y=1470)
O=D0+('/shorts_tiktok' if TK else '/shorts'); os.makedirs(O,exist_ok=True); F,SR=30,48000
for n,s in SH.items():
    for a,b in s['tramos']:
        for q in h.tomas: assert not (a<q['t']<a+.1 or b-.1<q['t']<b),f"{n}: el tramo {a}-{b} deja un fotograma suelto junto a la toma {q['id']} ({q['t']:.2f})"
dur=lambda s:sum(b-a for a,b in s['tramos'])
def pagina():
    P=O+'/index.html'; h.guion(); s=open(D0+'/film.js').read().replace('const tit=','let tit='); open(O+'/film.js','w').write(s+open(h.AQUI+'/vertical.js').read()); open(P,'w').write(open(D0+'/index.html').read())
def abre(p,s):
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None); g=b.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x))); g.goto('file://'+O+'/index.html'); assert not e,e
    g.evaluate('P=>load(P)',json.load(open(D0+'/P.json'))); r=g.evaluate('s=>prepara(s)',s); return b,g,r
cuadro=lambda g,t:base64.b64decode(g.evaluate('t=>{short(t);return V.toDataURL("image/jpeg",.94)}',t).split(',')[1])
def audio(n):
    s=SH[n]; M=int(h.END*SR); fx=np.zeros(M+3*SR); mu0=np.zeros(M+3*SR); sintes.R=np.random.default_rng(4); X={q['id']:q['t'] for q in h.tomas}; S={k:x for k,x in vars(sintes).items() if not k.startswith('__')}
    h.hist.sonido(dict(X=X,T=h.T,END=h.END,tomas=h.tomas,golpes=h.golpes,fx=fx,mu=mu0,fin=None),S)
    v=np.fromfile(D0+'/voz.f32',np.float32).astype(float); v=np.pad(v,(0,max(0,M-len(v)))); L=int(dur(s)*SR); E=int(.012*SR); c=lambda x:np.concatenate([(lambda y:(y.__setitem__(slice(0,E),y[:E]*np.linspace(0,1,E)),y.__setitem__(slice(-E,None),y[-E:]*np.linspace(1,0,E)),y)[2])(x[int(a*SR):int(b*SR)].copy()) for a,b in s['tramos']])[:L]
    vo,ef=c(v),c(fx); L=len(vo); mu=np.zeros(L+3*SR); p=sintes.pon; A=dict(Am=(110,220,261.6,329.6),F=(87.3,174.6,220,261.6),C=(130.8,196,261.6,329.6),G=(98,196,246.9,293.7),Em=(82.4,164.8,196,246.9),Dm=(73.4,146.8,220,293.7)); ms=s['musica']
    for (a,t),(_,z) in zip(ms,ms[1:]+[('',dur(s))]): p(mu,t,sintes.cuerdas(z-t+.4,A[a],.25,.4,0),.26)
    b=60/h.BPM; t=0; k=0
    while t<dur(s)-.4:
        ac=A[[a for a,q in ms if q<=t+.01][-1]]
        if not any(a<=t<z for a,z in s['calma']):
            p(mu,t,sintes.kick(),.55); p(mu,t+b/2,sintes.hat(),.16); p(mu,t,sintes.bajo(ac[0]/2 if ac[0]>90 else ac[0],b*.46),.17)
            if k%2: p(mu,t,sintes.snare(),.24)
            for z in range(4): p(mu,t+z*b/4,sintes.pling(ac[1+(k+z)%3]*2,.5),.055)
        elif k%2==0: p(mu,t,sintes.latido(),.5); p(mu,t+.17,sintes.latido(),.32)
        t+=b; k+=1
    p(mu,dur(s)-1.5,sintes.riser(1.45),.4); vo=vo/np.abs(v).max(); e=np.convolve(np.abs(vo),np.ones(SR//6)/(SR//6),'same'); du=np.clip(e/.05,0,1); m=vo*.95+ef*(1-.35*du)*.62+mu[:L]*(1-.6*du)*.42; m=np.tanh(m*1.05); m*=.93/np.abs(m).max()
    with wave.open(f'{O}/{n}.b.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((m*32767).astype('<i2').tobytes())
    # dos pasadas: se mide el volumen real y se ajusta a -14 LUFS, con limitador a -1,5 dB
    mide=lambda f:float(subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1].split('I:')[1].split('LUFS')[0])
    x=-14-mide(f'{O}/{n}.b.wav')
    for _ in range(3):
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{O}/{n}.b.wav','-af',f'volume={x:.2f}dB,alimiter=limit=0.8:level=false','-ar','48000','-ac','2',f'{O}/{n}.wav'],check=True); q=mide(f'{O}/{n}.wav'); x+=-14-q
        if abs(q+14)<.2: break
def tramo(a):
    from playwright.sync_api import sync_playwright
    n,k,i0,i1=a
    with sync_playwright() as p:
        b,g,_=abre(p,SH[n]); f=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -r {F} -i - -c:v libx264 -preset veryfast -crf 18 -threads 1 -pix_fmt yuv420p {O}/{n}{k}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(i0,i1): f.stdin.write(cuadro(g,i/F))
        f.stdin.close(); assert f.wait()==0; b.close()
def hoja(n):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b,g,r=abre(p,SH[n]); q=0; ts=[.05]
        for a,z in SH[n]['tramos']:
            for i,s in enumerate(h.tomas):
                x=max(a,s['t']); y=min(z,h.tomas[i+1]['t'] if i+1<len(h.tomas) else h.END)
                if y-x>.12: ts.append(q+x+.75*(y-x)-a)
            q+=z-a
        for i,t in enumerate(ts): open(f'{O}/{n}_{i:02}.jpg','wb').write(cuadro(g,t))
        b.close()
    subprocess.run(f'ffmpeg -v error -y -i {O}/{n}_%02d.jpg -frames:v 1 -vf scale=300:-2,tile=6x{-(-len(ts)//6)} {O}/hoja_{n}.jpg'.split(),check=True); [os.remove(f'{O}/{n}_{i:02}.jpg') for i in range(len(ts))]; return n,round(dur(SH[n]),1),len(ts)
if __name__=='__main__':
    N=sys.argv[4:] or list(SH); pagina()
    with ProcessPoolExecutor(4) as ex:
        if sys.argv[3]=='hoja': [print(x) for x in ex.map(hoja,N)]
        else:
            K=4; w=[ex.submit(audio,n) for n in N]; [x.result() for x in w]; list(ex.map(tramo,[(n,k,int(dur(SH[n])*F)*k//K,int(dur(SH[n])*F)*(k+1)//K) for n in N for k in range(K)]))
            for n in N:
                open(f'{O}/{n}.txt','w').write(''.join(f"file '{n}{k}.mp4'\n" for k in range(K))); subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i {O}/{n}.txt -i {O}/{n}.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {O}/short_{n}.mp4'.split(),check=True); print('LISTO',n)
