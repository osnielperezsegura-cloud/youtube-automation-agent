import asyncio,base64,json,os,subprocess,sys,wave,numpy as np,edge_tts
from playwright.sync_api import sync_playwright
F,SR=30,44100
TXT=["¿Sabías que un joven venció a un gigante con una sola piedra?",
"Según la Biblia, Goliat medía casi tres metros, y todos le tenían miedo.",
"Pero David, un pastor de ovejas, tomó cinco piedras lisas del arroyo.",
"Lanzó una con su honda, y el gigante cayó. ¿Cuál es tu gigante hoy?"]
async def tts(i,t):
    words=[]; c=edge_tts.Communicate(t,'es-MX-JorgeNeural',rate='+4%',boundary='WordBoundary',connector=None)
    with open(f'a{i}.mp3','wb') as f:
        async for x in c.stream():
            if x['type']=='audio': f.write(x['data'])
            elif x['type']=='WordBoundary': words.append([x['text'],x['offset']/1e7,x['duration']/1e7])
    return words
async def all_(): return [await tts(i,t) for i,t in enumerate(TXT)]
W=asyncio.run(all_())
A=[np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'a{i}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32) for i in range(4)]
S=[];t=.9
for a in A: S.append(t); t+=len(a)/SR+.35
END=t+.8; N=int(END*F)
# forma de la boca por cuadro: letras de cada palabra + volumen real
VIS=dict(a='A',á='A',e='E',é='E',i='E',í='E',y='E',o='O',ó='O',u='U',ú='U',ü='U',m='M',b='M',p='M',f='F',v='F')
mix=np.zeros(int(END*SR)+SR); mouth=['-']*N; words=[]
for k,(a,s,ws) in enumerate(zip(A,S,W)):
    mix[int(s*SR):int(s*SR)+len(a)]+=a*.95
    ref=np.percentile(np.abs(a),95)
    for w,o,d in ws:
        words.append([w.upper(),s+o,s+o+d])
        L=[VIS.get(c,'E' if c.isalpha() else None) for c in w.lower()]; L=[x for x in L if x] or ['A']
        for n in range(int((s+o)*F),min(N,int((s+o+d)*F)+1)):
            j=int((n/F-s)*SR); rms=np.sqrt(np.mean(a[max(0,j-700):j+700]**2)+1e-12)
            mouth[n]=L[min(len(L)-1,int(max(0,n/F-s-o)/d*len(L)))] if rms>ref*.06 else 'M'
# musica suave y efectos
u=np.arange(len(mix))/SR; pad=np.zeros(len(mix))
for i,ch in enumerate(((220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7),(164.8,207.7,246.9))*3):
    a0=i*3; e=np.clip((u-a0)/.8,0,1)*np.clip((a0+3.8-u)/.8,0,1)
    if a0<END: pad+=e*sum(np.sin(2*np.pi*f*u) for f in ch)
mix+=pad*.006
rs=np.random.RandomState(2)
def add(t,x,g): i=int(t*SR); mix[i:i+len(x)]+=x*g
def whoosh(d=.45): m=int(d*SR); return np.convolve(rs.randn(m),np.ones(24)/24,'same')*np.sin(np.pi*np.arange(m)/m)**2
for s in S[1:]: add(s-.3,whoosh(),.4)
def thud(d=.5): v=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(120-100*v)*v)*np.exp(-v*9)
hitw=next(w for w in W[3] if w[0].lower().startswith('cay'))
CAY=S[3]+hitw[1]
add(CAY-.4,whoosh(.4),.8); add(CAY+.45,thud(),.8)
with wave.open('mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((np.clip(mix[:int(END*SR)],-1,1)*32000).astype(np.int16).tobytes())
P=dict(S=S,END=END,mouth=''.join(mouth),words=words,cay=CAY)
open('index.html','w').write('<meta charset=utf-8><body style="margin:0"><canvas id=c width=1080 height=1920></canvas><script src=film.js></script>')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('file://'+os.path.abspath('index.html'))
    pg.evaluate('P=>window.P=P',P)
    def frame(t):
        r=pg.evaluate('t=>{draw(t);return c.toDataURL("image/jpeg",.93)}',t); assert not errs,errs; return base64.b64decode(r.split(',')[1])
    print('dur',round(END,2))
    if sys.argv[1]=='test':
        for i,t in enumerate([.5,S[0]+1.6,S[1]+2.2,S[2]+3,CAY-.15,CAY+1.3]): open(f't{i}.jpg','wb').write(frame(t))
        subprocess.run('ffmpeg -v error -y -i t%d.jpg -vf scale=360:-1,tile=6x1 -frames:v 1 test.png',shell=True,check=True)
    else:
        ff=subprocess.Popen('ffmpeg -v error -y -f image2pipe -r 30 -i - -i mix.wav -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart narrador.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(N): ff.stdin.write(frame(i/F))
        ff.stdin.close(); assert ff.wait()==0
    b.close()
