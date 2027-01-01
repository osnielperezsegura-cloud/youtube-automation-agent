"""Version agresiva, vertical u horizontal. Uso: python3 hacer.py CARPETA HISTORIA datos|test SEG...|full
HISTORIA: carpeta dentro de historias/ (tom20 vertical, llamada horizontal).
CARPETA: carpeta de trabajo con voz.f32 y tiempos.json (ver ../animacion/voz.py y tiempos.py)."""
import sys,os,json,re,wave,base64,subprocess,numpy as np
from concurrent.futures import ProcessPoolExecutor
AQUI=os.path.dirname(os.path.abspath(__file__)); D=os.path.abspath(sys.argv[1]); F,SR=30,48000
HIST=sys.argv[2]; sys.path.insert(0,AQUI); sys.path.insert(0,f'{AQUI}/historias/{HIST}'); import historia as hist, sintes
TOMAS,GOLPES,BPM=hist.TOMAS,hist.GOLPES,hist.BPM
J=json.load(open(D+'/tiempos.json')); P=J['partes']; END=J['total']; n=int(END*F); M=int(END*SR)
lim=lambda s:re.sub(r'[^a-záéíóúñü0-9]','',s.lower())
def pal(p,w,k=1): return [q for q in P[p]['pal'] if lim(q[2])==w][k-1]
def T(p,w,k=1): return pal(p,w,k)[0]
SUB=dict(getattr(hist,'SUSCRIBE_OP',{}),t=T(*hist.SUSCRIBE)) if getattr(hist,'SUSCRIBE',None) else None  # SUSCRIBE=(parte,palabra,n): cartel mudo de 3 s
tomas=[]
for id,p,w,k,tr,ca in TOMAS:
    t=0 if not tomas else P[-1]['pal'][-1][1]+.45 if w=='FIN' else P[p]['ini']-.1 if w is None else T(p,w,k)-.1
    tomas.append(dict(id=id,t=round(t,3),tr=tr,calma=ca))
assert all(a['t']<b['t'] for a,b in zip(tomas,tomas[1:])),'tomas fuera de orden'
golpes=[round(T(p,w,k)+o,3) for p,w,k,o in GOLPES]
def datos():
    v=np.fromfile(D+'/voz.f32',np.float32).astype(float)[:M]; v=np.pad(v,(0,M-len(v))); VIS=dict(zip('aáeéiíyoóuúü','AAEEEEEOOUUU')); mouth=[['M',0] for _ in range(n)]
    for p in P:
        if p.get('quien')=='N': continue            # dialogo: el narrador no mueve los labios de nadie
        i0,i1=int(p['ini']*SR),int(p['fin']*SR); ref=np.percentile(np.abs(v[i0:i1]),95)
        for a,z,w in p['pal']:
            L=[VIS.get(c,'M' if c in 'mbpfv' else '') for c in lim(w)]; L=[x for x in L if x] or ['E']
            for q in range(round(a*F),min(n,round(z*F)+1)):
                j=int(q/F*SR); rms=np.sqrt(np.mean(v[max(0,j-600):j+900]**2)+1e-12); op=float(np.clip((rms/ref-.05)*2.2,0,1)); x=L[min(len(L)-1,int(max(0,q/F-a)/max(z-a,.01)*len(L)))]; mouth[q]=[x,0 if x=='M' else round(max(.18 if op>.02 else 0,op),2)]
    words=[[w,a,z,i] for i,p in enumerate(P) for a,z,w in p['pal']]
    json.dump(dict(tomas=tomas,golpes=golpes,mouth=mouth,words=words,END=END,bpm=BPM,sub=SUB,**(dict(quien=[p['quien'] for p in P],env=[round(float(np.clip(np.sqrt(np.mean(v[int(q/F*SR):int(q/F*SR)+1600]**2))/.16,0,1)),2) for q in range(n)]) if 'quien' in P[0] else {})),open(D+'/P.json','w'),ensure_ascii=False); sonido(v)
    guion()
    print('duracion',round(END,1),'tomas',len(tomas),'golpes',len(golpes))
def guion():
    tom=subprocess.run(['node',AQUI+'/../../../personajes/tom/pose.js','fuente'],capture_output=True,text=True,check=True).stdout
    h=lambda f:open(AQUI+'/'+f).read()
    # arte.js define g y T; tom.js oficial va despues y todo se ejecuta como un solo guion
    a=h('arte.js'); k=a.index('\n',a.index('var g=')); open(D+'/film.js','w').write(f'window.ANCHO={hist.ANCHO};window.ALTO={hist.ALTO};\n'+a[:k+1]+tom+'\n'+a[k+1:]+h('motor.js')+''.join(h(f'historias/{HIST}/{f}') for f in ('arte.js','tomas.js') if os.path.exists(f'{AQUI}/historias/{HIST}/{f}')))
    open(D+'/index.html','w').write('<meta charset=utf-8><body style="margin:0"><canvas id=c width='+str(hist.ANCHO)+' height='+str(hist.ALTO)+'></canvas><script src=film.js></script>')
def sonido(v):
    fx=np.zeros(M+3*SR); mu=np.zeros(M+3*SR); sintes.R=np.random.default_rng(4)
    X={s['id']:s['t'] for s in tomas}
    if hasattr(hist,'voz'): v=hist.voz(v,T,pal)
    hist.sonido(dict(X=X,T=T,END=END,tomas=tomas,golpes=golpes,fx=fx,mu=mu,fin=lambda i:([s['t'] for s in tomas]+[END])[[s['id'] for s in tomas].index(i)+1]),{k:x for k,x in vars(sintes).items() if not k.startswith('__')})
    if SUB: sintes.pon(fx,SUB['t'],sintes.pop(),.3); sintes.pon(fx,SUB['t']+1.12,sintes.pling(1319,1.),.16)
    v=v/np.abs(v).max(); e=np.convolve(np.abs(v),np.ones(SR//6)/(SR//6),'same'); duck=np.clip(e/.05,0,1); m=v*.95+fx[:M]*(1-.35*duck)*.62+mu[:M]*(1-.6*duck)*.42
    m*=np.minimum(1,(M-np.arange(M))/(.6*SR)); m=np.tanh(m*1.05); m*=.93/np.abs(m).max()
    with wave.open(D+'/bruto.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((m*32767).astype('<i2').tobytes())
    N='loudnorm=I=-14:TP=-1.5:LRA=9'; x=''
    for k in range(3):                           # loudnorm se queda corto: se mide y se sube lo que falte, con limitador
        subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/bruto.wav','-af',N+x,'-ar','48000','-ac','2',D+'/audio.wav'],check=True)
        em=subprocess.run(['ffmpeg','-hide_banner','-i',D+'/audio.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
        f=-14-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',em)[-1]); G=f+(G if k else 0)
        if abs(f)<.3: break
        x=f',volume={G:.2f}dB,alimiter=limit=0.82:level=false'
def abre(p):
    x='/opt/pw-browsers/chromium'; br=p.chromium.launch(executable_path=x) if os.path.exists(x) else p.chromium.launch(); pg=br.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('file://'+D+'/index.html'); assert not errs,errs; pg.evaluate('P=>load(P)',json.load(open(D+'/P.json'))); return br,pg
def cuadro(pg,t): return base64.b64decode(pg.evaluate('t=>{draw(t);return c.toDataURL("image/jpeg",.93)}',t).split(',')[1])
def tramo(a):
    from playwright.sync_api import sync_playwright
    k,i0,i1=a
    with sync_playwright() as p:
        br,pg=abre(p); ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -r {F} -i - -c:v libx264 -preset veryfast -crf 19 -threads 1 -pix_fmt yuv420p {D}/a{k:02}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(i0,i1): ff.stdin.write(cuadro(pg,i/F))
        ff.stdin.close(); assert ff.wait()==0; br.close()
if __name__=='__main__':
    o=sys.argv[3]
    if o=='datos': datos()
    elif o=='guion': guion()
    elif o=='test':
        from playwright.sync_api import sync_playwright
        import time
        with sync_playwright() as p:
            br,pg=abre(p); ts=[float(x) for x in sys.argv[4:]] or [s['t']+.72*((tomas[i+1]['t'] if i+1<len(tomas) else END)-s['t']) for i,s in enumerate(tomas)]; t0=time.time()
            for i,t in enumerate(ts): open(f'{D}/h{i:02}.jpg','wb').write(cuadro(pg,t))
            print(len(ts),'cuadros',round((time.time()-t0)/len(ts),3),'s c/u'); br.close()
        co=7 if hist.ALTO>hist.ANCHO else 4; subprocess.run(f'ffmpeg -v error -y -i {D}/h%02d.jpg -frames:v 1 -vf scale={270 if hist.ALTO>hist.ANCHO else 480}:-2,tile={co}x{-(-len(ts)//co)} {D}/hoja.jpg'.split(),check=True); [os.remove(f'{D}/h{i:02}.jpg') for i in range(len(ts))]
    else:
        N=16
        with ProcessPoolExecutor(os.cpu_count()) as ex: list(ex.map(tramo,[(k,n*k//N,n*(k+1)//N) for k in range(N)]))
        open(D+'/lista.txt','w').write(''.join(f"file 'a{k:02}.mp4'\n" for k in range(N)))
        subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i {D}/lista.txt -i {D}/audio.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {D}/agresivo.mp4'.split(),check=True); print('LISTO')
