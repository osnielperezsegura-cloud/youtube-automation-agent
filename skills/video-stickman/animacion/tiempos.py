# Acorta los silencios largos de la voz y calcula los tiempos de cada palabra.
# Dialogo (voz_dialogo.py): usa el silencio propio de cada parte y guarda quien habla.
# Opcional: python3 tiempos.py PAUSA PAUSA_LARGA ENTRE COLA (centesimas, centesimas, segundos, segundos)
import sys,json,subprocess,re,numpy as np
A=sys.argv[1:]; PA,PL,EN,CO=(int(A[0]),int(A[1]),float(A[2]),float(A[3])) if len(A)==4 else (46,62,.38,1.6)
SR=48000
d=json.load(open('voz.json')); out=[]; t0=0.25; pistas=[]
for i,(txt,ws) in enumerate(zip(d['textos'],d['palabras'])):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/{i}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    env=np.abs(a); hop=SR//100
    rms=np.array([env[k:k+hop].mean() for k in range(0,len(a),hop)]); voz=rms>0.006
    keep=np.ones(len(rms),bool); run=0
    maxs=PA if 'tras' in d else PL if i in(6,8,9) else PA
    k=0
    while k<len(voz):
        if voz[k]: k+=1; continue
        j=k
        while j<len(voz) and not voz[j]: j+=1
        if k==0: keep[0:max(0,j-4)]=False
        elif j==len(voz): keep[k+12:]=False
        elif j-k>maxs: m=k+maxs//2; keep[m:j-(maxs-maxs//2)]=False
        k=j
    pos=np.concatenate([[0],np.cumsum(keep)])/100
    b=np.concatenate([a[k*hop:(k+1)*hop] for k in range(len(rms)) if keep[k]])
    toks=txt.split(); q=0; pal=[]
    limpio=lambda s:re.sub(r'[^\wáéíóúñü]','',s.lower())
    for s,du,w in ws:
        for part in w.split():
            assert limpio(part)==limpio(toks[q]),(part,toks[q])
            f=lambda x:pos[min(len(pos)-1,int(x*100))]
            pal.append([round(t0+f(s),3),round(t0+f(s+du),3),toks[q]]); q+=1
    assert q==len(toks),(i,q,len(toks))
    dur=len(b)/SR; out.append({'ini':t0,'fin':t0+dur,'pal':pal,**({'quien':d['quien'][i],'paso':d['paso'][i]} if 'quien' in d else {})}); pistas.append((t0,b)); t0+=dur+(d['tras'][i] if 'tras' in d else EN)
total=t0+CO
mix=np.zeros(int(total*SR),np.float32)
for s,b in pistas: p=int(s*SR); mix[p:p+len(b)]+=b*(.11/max(1e-4,np.sqrt(np.mean(b[np.abs(b)>.01]**2))) if 'tras' in d else 1)
mix.tofile('voz.f32'); json.dump({'total':total,'partes':out},open('tiempos.json','w'),ensure_ascii=False)
print(round(total,1),[round(o['ini'],1) for o in out])
