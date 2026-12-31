"""Voces del dialogo con tiempos por palabra. Uso: PYTHON voz.py CARPETA   (paquetes: piper-tts faster-whisper; o edge-tts certifi con "motor":"edge")
CARPETA/guion.json: {"motor":"piper"|"edge"|"archivos","pausa":.3,"lineas":[{"quien":"elena"|"jesus","texto":"...","pausa":.6}]}
- piper: voces gratis del canal en CARPETA/voces/*.onnx (o la carpeta PIPER_VOCES).
- archivos: audios ya hechos (por ejemplo ElevenLabs aprobado) en CARPETA/voz/0.mp3, 1.mp3...
Crea voz.f32 y tiempos.json, que es lo que lee hacer.py."""
import sys,os,json,re,subprocess,difflib,wave,asyncio,glob,numpy as np
os.environ.setdefault('HF_HUB_DISABLE_XET','1')   # descarga normal: la red puede bloquear la otra
D=os.path.abspath(sys.argv[1]); G=json.load(open(D+'/guion.json')); SR=48000; MOTOR=G.get('motor','piper'); L=G['lineas']; os.makedirs(D+'/voz',exist_ok=True)
PIPER={'elena':'es_MX-claude-high','jesus':'es_ES-davefx-medium'}; EDGE={'elena':'es-MX-DaliaNeural','jesus':'es-US-AlonsoNeural'}
PIPER.update(G.get('voces',{}) if MOTOR=='piper' else {}); EDGE.update(G.get('voces',{}) if MOTOR=='edge' else {})
lim=lambda s:re.sub(r'[^a-záéíóúñü0-9]','',s.lower())
def leer(p,sr=SR): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def tokens(t): return [w for w in t.split() if lim(w)]
def alinea(p,txt):
    """Tiempos de cada palabra del guion: whisper escucha y se empareja con el texto real; lo que falte se reparte por letras."""
    global W
    if 'W' not in globals():
        from faster_whisper import WhisperModel; W=WhisperModel('base',device='cpu',compute_type='int8')
    s,_=W.transcribe(leer(p,16000),language='es',word_timestamps=True,temperature=0,beam_size=1,max_new_tokens=90,condition_on_previous_text=False,hotwords=txt); oido=[(lim(w.word),w.start,w.end) for x in s for w in x.words if lim(w.word)]
    T=tokens(txt); r=[None]*len(T)
    for a,b,n in difflib.SequenceMatcher(None,[lim(w) for w in T],[o[0] for o in oido],autojunk=False).get_matching_blocks():
        for k in range(n): r[a+k]=[oido[b+k][1],oido[b+k][2]]
    a=np.abs(leer(p)); e=np.where(a>.02*a.max()/.5)[0]; ini,fin=e[0]/SR,e[-1]/SR; i=0; faltan=sum(x is None for x in r)
    while i<len(T):
        if r[i]: i+=1; continue
        j=i
        while j<len(T) and r[j] is None: j+=1
        t0=r[i-1][1] if i else ini; t1=max(t0+.12*(j-i),r[j][0] if j<len(T) else fin); q=np.cumsum([0]+[len(lim(w))+1 for w in T[i:j]]); q=q/q[-1]
        for k in range(i,j): r[k]=[t0+(t1-t0)*q[k-i],t0+(t1-t0)*q[k-i+1]]
        i=j
    if faltan: print('  sin reconocer:',faltan,'de',len(T),'palabras (tiempo estimado):',txt[:50])
    for k in range(1,len(r)): r[k][0]=max(r[k][0],r[k-1][0]+.05); r[k][1]=max(r[k][1],r[k][0]+.05)
    return r
def hacer(i,l):
    q,t=l['quien'],l['texto']; di=l.get('decir',t)   # "decir": pronunciacion distinta del subtitulo, mismas palabras
    if MOTOR=='archivos': p=next(p for p in glob.glob(f'{D}/voz/{i}.*')); return leer(p),alinea(p,t)
    if MOTOR=='edge':
        import certifi
        if os.environ.get('SSL_CERT_FILE'): certifi.where=lambda:os.environ['SSL_CERT_FILE']
        import edge_tts
        async def f():
            w=[]
            with open(f'{D}/voz/{i}.mp3','wb') as h:
                async for c in edge_tts.Communicate(di,EDGE[q],rate=l.get('ritmo','+0%'),pitch=l.get('tono','+0Hz'),boundary='WordBoundary').stream():
                    if c['type']=='audio': h.write(c['data'])
                    else: w+=[[c['offset']/1e7,(c['offset']+c['duration'])/1e7]]*len(c['text'].split())
            return w
        w=asyncio.run(f()); p=f'{D}/voz/{i}.mp3'; return leer(p),([list(x) for x in w] if len(w)==len(tokens(t)) else alinea(p,t))
    from piper import PiperVoice,SynthesisConfig
    v=next(c for d in(D+'/voces',os.environ.get('PIPER_VOCES','')) if os.path.exists(c:=f'{d}/{PIPER[q]}.onnx')); VO=globals().setdefault('VO',{}); VO[v]=VO.get(v) or PiperVoice.load(v); p=f'{D}/voz/{i}.wav'
    with wave.open(p,'wb') as h: VO[v].synthesize_wav(di,h,syn_config=SynthesisConfig(length_scale=l.get('lento',1.0),noise_scale=l.get('vida',.7)))
    return leer(p),alinea(p,t)
t=G.get('entrada',.3); partes=[]; pistas=[]
for i,l in enumerate(L):
    a,r=hacer(i,l); e=np.where(np.abs(a)>.012)[0]; c0=max(0,e[0]-int(.04*SR)); c1=min(len(a),e[-1]+int(.12*SR)); a=a[c0:c1]; o=c0/SR; rms=np.sqrt((a[np.abs(a)>.01]**2).mean()); a=a*(.12/rms); d=len(a)/SR
    pal=[[round(t+float(np.clip(x-o,0,d)),3),round(t+float(np.clip(y-o,.05,d)),3),w] for (x,y),w in zip(r,tokens(l['texto']))]
    partes.append(dict(ini=round(t,3),fin=round(t+d,3),quien=l['quien'],pal=pal)); pistas.append((t,a)); t+=d+l.get('pausa',G.get('pausa',.3))
total=t+G.get('cola',.5); m=np.zeros(int(total*SR)+SR,np.float32)
for s,a in pistas: k=int(s*SR); m[k:k+len(a)]+=a
m[:int(total*SR)].tofile(D+'/voz.f32'); json.dump(dict(total=total,partes=partes),open(D+'/tiempos.json','w'),ensure_ascii=False); print('total',round(total,1),[(p['quien'][0],p['ini'],p['fin']) for p in partes])
