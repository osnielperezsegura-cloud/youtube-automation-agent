"""Dialogo a dos voces (gratis, edge-tts) con tiempos por palabra.
Uso, en la carpeta de trabajo: python3 voz_dialogo.py GUION.md [CALMAS] [PARTE:SEGUNDOS,...]   (despues, tiempos.py)
Lee la tabla del guion: «N: ... T: ...». Cada replica es una parte; «…» suelto es un silencio y parte la replica.
CALMAS: pasos emotivos separados por comas (voz mas lenta). PARTE:SEGUNDOS alarga un silencio. Imprime el numero de cada parte para historia.py."""
import os,sys,re,asyncio,json,certifi
if os.environ.get("SSL_CERT_FILE"): certifi.where=lambda:os.environ["SSL_CERT_FILE"]
import edge_tts
VOZ={'N':'es-MX-JorgeNeural','T':'es-US-AlonsoNeural'}
calmas={int(x) for x in sys.argv[2].split(',')} if len(sys.argv)>2 else set()
extra=dict((int(a),float(b)) for a,b in (x.split(':') for x in sys.argv[3].split(','))) if len(sys.argv)>3 else {}
L=[]                                            # [quien, texto, paso, silencio despues]
for l in open(sys.argv[1]):
    c=[x.strip() for x in l.strip().strip('|').split(' | ')]
    if not(l.startswith('| ') and c[0].isdigit()): continue
    paso=int(c[0])
    if L: L[-1][3]+=.35                          # cambio de paso
    for q,txt in re.findall(r'\b([NT]): (.*?)(?= [NT]: |$)',c[2]):
        for i,tr in enumerate(re.split(r'(?:^|\s)…(?=\s|$)',txt)):
            if i: L[-1][3]+=.75
            if tr.strip(): L.append([q,tr.strip(),paso,.32])
for i,s in extra.items(): L[i][3]+=s
def tono(q,t,p):
    grito='¡' in t
    if q=='N': return ('-13%' if p in calmas else '-5%'),'-8Hz'
    return ('-8%' if p in calmas and not grito else '+9%' if grito else '+1%'),('+20Hz' if grito else '+10Hz')
async def una(i,q,t,p):
    r,h=tono(q,t,p)
    for k in range(4):
        try:
            w=[]; b=b''
            async for ch in edge_tts.Communicate(t,VOZ[q],rate=r,pitch=h,boundary='WordBoundary').stream():
                if ch['type']=='audio': b+=ch['data']
                else: w.append([ch['offset']/1e7,ch['duration']/1e7,ch['text']])
            assert b and w; open(f'voz/{i}.mp3','wb').write(b); return w
        except Exception as e:
            if k==3: raise
            await asyncio.sleep(2*(k+1))
async def main():
    os.makedirs('voz',exist_ok=True); s=asyncio.Semaphore(4)
    async def f(i,a):
        async with s: return await una(i,a[0],a[1],a[2])
    r=await asyncio.gather(*[f(i,a) for i,a in enumerate(L)])
    json.dump({'textos':[a[1] for a in L],'quien':[a[0] for a in L],'paso':[a[2] for a in L],'tras':[round(a[3],2) for a in L],'palabras':r},open('voz.json','w'),ensure_ascii=False)
    for i,a in enumerate(L): print(i,a[2],a[0],a[1],'' if a[3]<.4 else f'({a[3]:.2f})')
asyncio.run(main())
