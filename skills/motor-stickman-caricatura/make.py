import asyncio,base64,json,os,subprocess,sys,wave,numpy as np,edge_tts
from playwright.sync_api import sync_playwright
F,SR=30,44100
HIST=json.load(open('historia.json',encoding='utf-8')); E=HIST['escenas']
L=[(HIST['voz'],HIST['velocidad'],HIST['tono'],e['texto']) for e in E]
G=[e['gestos'] for e in E]
KEYS=[e['id'] for e in E]
async def tts(i,v,r,p,t):
    ws=[]; c=edge_tts.Communicate(t,v,rate=r,pitch=p,boundary='WordBoundary',connector=None)
    with open(f'a{i}.mp3','wb') as f:
        async for x in c.stream():
            if x['type']=='audio': f.write(x['data'])
            elif x['type']=='WordBoundary': ws.append([x['text'],x['offset']/1e7,x['duration']/1e7])
    return ws
async def all_(): return [await tts(i,*l) for i,l in enumerate(L)]
W=asyncio.run(all_())
A=[np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'a{i}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32) for i in range(len(L))]
GAP=[e['pausa'] for e in E]
S=[];t=.45
for a,g in zip(A,GAP): S.append(t); t+=len(a)/SR+g
extra=(HIST['duracion']-1.6-t)/(len(A)-1)
if extra>0: S=[s+extra*i for i,s in enumerate(S)]; voice0=None; t+=extra*(len(A)-1)
END=max(float(HIST['duracion']),t+1.6); n=int(END*F); M=int(END*SR)
VIS=dict(a='A',á='A',e='E',é='E',i='E',í='E',y='E',o='O',ó='O',u='U',ú='U',ü='U',m='M',b='M',p='M',f='M',v='M')
voice=np.zeros(M+SR); mouth=[['M',0] for _ in range(n)]; words=[]; cues=[]
for k,(a,s,ws) in enumerate(zip(A,S,W)):
    voice[int(s*SR):int(s*SR)+len(a)]+=a
    ref=np.percentile(np.abs(a),95); cues.append([s-.15,'explain'])
    for w,o,d in ws:
        W_=w.upper(); words.append([W_,s+o,s+o+d,k])
        if W_ in G[k]: cues.append([s+o-.12,G[k][W_]])
        v=[VIS.get(c,'') for c in w.lower() if c.isalpha()]; v=[x for x in v if x] or ['E']
        for q in range(int(round((s+o)*F)),min(n,int(round((s+o+d)*F))+1)):
            j=int((q/F-s)*SR); seg=a[max(0,j-500):j+800]; rms=np.sqrt(np.mean(seg**2)+1e-12) if len(seg) else 0
            x=v[min(len(v)-1,int(max(0,q/F-s-o)/max(d,.01)*len(v)))]
            op=float(np.clip((rms/ref-.05)*2.2,0,1))
            mouth[q]=[x,0 if x=='M' else round(max(.18 if op>.02 else 0,op),2)]
    cues.append([s+len(a)/SR+.1,'rest'])
cues.sort()
for q in range(1,n-1):
    if mouth[q][1]: mouth[q][1]=round(.7*mouth[q][1]+.15*(mouth[q-1][1]+mouth[q+1][1]),2)
rs=np.random.RandomState(4); mix=np.zeros(M+SR)
def add(t,x,g):
    i=int(max(0,t)*SR); x=x[:max(0,len(mix)-i)]; mix[i:i+len(x)]+=x*g
def tt(d): return np.arange(int(d*SR))/SR
def kick(): u=tt(.3); return np.sin(2*np.pi*(45*u+90*(1-np.exp(-u*30))/30))*np.exp(-u*12)
def snare(): u=tt(.18); return rs.randn(len(u))*np.exp(-u*24)+np.sin(2*np.pi*190*u)*np.exp(-u*20)*.5
def hat(): u=tt(.05); return np.diff(rs.randn(len(u)+1))*np.exp(-u*80)
def whoosh(d=.35): m=int(d*SR); return np.convolve(rs.randn(m),np.ones(18)/18,'same')*(np.arange(m)/m)**2
def impact(): u=tt(.9); return np.sin(2*np.pi*(38*u+60*(1-np.exp(-u*18))/18))*np.exp(-u*4)+rs.randn(len(u))*np.exp(-u*30)*.4
def thunder(): u=tt(2.0); x=np.convolve(rs.randn(len(u)),np.ones(150)/150,'same')*6; return x*np.exp(-u*1.8)*np.clip(u*40,0,1)
beat=60/128; b=0; t=0
while t<END-1.2:
    add(t,kick(),.30)
    if b%2: add(t,snare(),.09)
    add(t+beat/2,hat(),.10); add(t,hat(),.05)
    u=tt(beat*.9); f=(55,55,65.4,49)[(b//4)%4]; add(t,np.tanh(3*np.sin(2*np.pi*f*u))*np.exp(-u*3)*np.clip(u*100,0,1),.07)
    t+=beat; b+=1
cuts=S[1:]+[S[6]+w[1] for w in W[6] if w[0].lower()!='y'][1:]
for c in cuts: add(c-.45,whoosh(),.6); add(c-.1,impact(),.38)
add(0,impact(),.6); add(S[7]-.1,thunder(),.5); add(S[7]+1.6,thunder(),.35); add(S[8]+.6,thunder(),.3)
for k in range(5): add(S[4]+.25+k*.45,impact(),.3)
u=tt(S[9]-S[7]); rain=np.diff(rs.randn(len(u)+1))*np.clip(u*2,0,1)*np.clip((u[-1]-u)*2,0,1); add(S[7]-.1,rain,.055)
for k,f in enumerate((523,659,784,1047,1319)): u=tt(1.6); add(S[11]+k*.11,np.sin(2*np.pi*f*u)*np.exp(-u*2.5),.07)
# la musica baja cuando hay voz
env=np.convolve(np.abs(voice),np.ones(4000)/4000,'same'); mix=mix[:M]*(1-.45*np.clip(env[:M]*14,0,1))+voice[:M]*1.05
mix=np.tanh(mix*1.05)
with wave.open('mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((mix*31000).astype(np.int16).tobytes())
anim=[[w[0],S[6]+w[1]] for w in W[6] if w[0].lower()!='y']
P=dict(K=KEYS,S=S,END=END,mouth=mouth,cues=cues,words=words,anim=anim)
open('index.html','w').write('<meta charset=utf-8><body style="margin:0"><canvas id=c width=1920 height=1080></canvas><script src=art.js></script><script src=film.js></script>')
json.dump(dict(P=P,n=n),open('P.json','w'))
if sys.argv[1]=='json': sys.exit()
if sys.argv[1]=='full': sys.exit(subprocess.call([sys.executable,'par.py']))
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('file://'+os.path.abspath('index.html'))
    pg.evaluate('P=>load(P)',P)
    def frame(t):
        r=pg.evaluate('t=>{draw(t);return c.toDataURL("image/jpeg",.93)}',t); assert not errs,errs; return base64.b64decode(r.split(',')[1])
    print('dur',round(END,2))
    if sys.argv[1]=='test':
        ts=[S[0]+1.2,S[1]+2.5,S[3]+2.8,S[4]+1.2,anim[0][1]+.45,S[7]+3.6,S[9]+2.5,S[10]+2.4,S[12]+2.5]
        for i,t in enumerate(ts): open(f't{i}.jpg','wb').write(frame(t))
        subprocess.run('ffmpeg -v error -y -i t%d.jpg -vf scale=640:-1,tile=3x3 -frames:v 1 test.png',shell=True,check=True)
    br.close()
