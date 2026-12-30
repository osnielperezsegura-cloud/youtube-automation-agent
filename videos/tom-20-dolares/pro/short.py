import asyncio,base64,json,os,subprocess,wave,numpy as np,certifi
if os.path.exists('/root/.ccr/ca-bundle.crt'): certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
import edge_tts
from playwright.sync_api import sync_playwright
F,SR=30,44100
S=[('n','Veinte dólares. ¿Zapatillas... o comida para diez?'),
('t','¡Mis zapatillas! ¡Y están de oferta!'),
('n','Pero Tom vio a alguien que no había comido en todo el día.'),
('t','Son diez personas... y yo solo tengo veinte dólares.'),
('n','¿Alcanza? Las cuentas te van a sorprender.'),
('n','Mira el video completo. ¿Tú qué harías?')]
VOZ={'n':('es-US-AlonsoNeural','+10%','+0Hz'),'t':('es-MX-JorgeNeural','+10%','+12Hz')}
async def tts(i,w,t):
    v,r,p=VOZ[w]; ws=[]; c=edge_tts.Communicate(t,v,rate=r,pitch=p,boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY'))
    with open(f's{i}.mp3','wb') as f:
        async for x in c.stream():
            if x['type']=='audio': f.write(x['data'])
            elif x['type']=='WordBoundary': ws.append([x['text'],x['offset']/1e7,x['duration']/1e7])
    return ws
async def all_(): return [await tts(i,*s) for i,s in enumerate(S)]
W=asyncio.run(all_())
A=[np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f's{i}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32) for i in range(len(S))]
st=[];t=.15
for a in A: st.append(t); t+=len(a)/SR+.12
END=t+1.3; n=int(END*F); M=int(END*SR)
voice=np.zeros(M+SR); mouth=[0]*n; words=[]
for k,(a,s,ws) in enumerate(zip(A,st,W)):
    voice[int(s*SR):int(s*SR)+len(a)]+=a; ref=np.percentile(np.abs(a),95); txt=S[k][1]; pos=0
    for w,o,d in ws:
        j=txt.lower().find(w.lower(),pos); shown=w
        if j>=0:
            e=j+len(w)
            while e<len(txt) and txt[e] in '.,:;!?': e+=1
            b=j-1 if j>0 and txt[j-1] in '¡¿' else j; shown=txt[b:e]; pos=e
        words.append([shown,s+o,s+o+d,k])
    if S[k][0]=='t':
        for q in range(int(s*F),min(n,int((s+len(a)/SR)*F))):
            j=int((q/F-s)*SR); seg=a[max(0,j-500):j+800]; mouth[q]=round(float(np.clip((np.sqrt(np.mean(seg**2)+1e-12)/ref-.05)*2.2,0,1)),2)
rs=np.random.RandomState(7); mus=np.zeros(M+SR)
def tt(d): return np.arange(int(d*SR))/SR
def put(t,x,g):
    i=int(max(0,t)*SR); x=x[:max(0,len(mus)-i)]; mus[i:i+len(x)]+=x*g
def heart(): u=tt(.22); return np.sin(2*np.pi*52*u)*np.exp(-u*18)
def boom(): u=tt(1.8); return np.sin(2*np.pi*(34*u+50*(1-np.exp(-u*9))/9))*np.exp(-u*2)+np.convolve(rs.randn(len(u)),np.ones(60)/60,'same')*np.exp(-u*5)*3
def riser(d): u=tt(d); return (np.convolve(rs.randn(len(u)),np.ones(6)/6,'same')*.6+np.sin(2*np.pi*(90*u+260*u*u/d))*.4)*(u/d)**3
def pad(d,fs):
    u=tt(d); x=sum(np.sin(h*2*np.pi*f*(1+q)*u)/h**1.5 for f in fs for q in (-.004,.004) for h in range(1,6))
    return x*np.clip(u/.8,0,1)*np.clip((d-u)/.6,0,1)/(2*len(fs))
put(0,boom(),.4)
for i in range(1,len(S)): put(st[i]-1.0,riser(1.0),.16); put(st[i],boom(),.34)
t=.4
while t<END-1: put(t,heart(),.4); put(t+.19,heart(),.26); t+=.72 if t<st[2] else .58
put(st[2],pad(st[4]-st[2],(73.4,110,146.8,174.6)),.28); put(st[4],pad(END-st[4],(130.8,196,261.6,329.6)),.30)
env=np.convolve(np.abs(voice),np.ones(4000)/4000,'same'); duck=np.clip(env[:M]*14,0,1)
mix=np.tanh(mus[:M]*(1-.45*duck)+voice[:M]*1.1)
with wave.open('short.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((mix*31000).astype(np.int16).tobytes())
P=dict(S=st,END=END,mouth=mouth,words=words,who=[s[0] for s in S])
JS=r'''
window.setup=P=>{P0=P;c.width=1080;c.height=1920;for(const v of[CH,RIM]){v.width=1080;v.height=1920}
  SKY=layer(()=>street())};
function T_(s,x,y,size,col,k,rot=0){if(k<=0)return;g.save();g.font=`italic 900 ${size}px "DejaVu Sans"`;const w=g.measureText(s).width,f=Math.min(1,960/w),j=Math.max(0,k-1)*20;
  g.translate(x+j*Math.sin(T*90),y-Math.max(0,k-1)*120);g.rotate(rot);g.scale(k*f,k*f);g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=size*.26;g.strokeStyle='#0b0612';g.strokeText(s,9,11);g.strokeText(s,0,0);g.fillStyle=col;g.fillText(s,0,0);g.restore()}
const folk=(t0,t,happy)=>{for(let i=0;i<10;i++){const a=slam(t-t0-i*.07);if(a)person(150+(i%5)*195,1330+Math.floor(i/5)*300,.6*a,i,happy)}};
function me(x,y,s,o){shadow(x,y+4,230*s);const main=g,q=CH.getContext('2d');q.clearRect(0,0,1080,1920);g=q;g.save();g.translate(x,y);g.scale(s,s);tom(o);g.restore();g=main;g.drawImage(CH,0,0)}
window.draw=t=>{const P=P0,{S,END,words}=P;let i=0;for(let k=1;k<S.length;k++)if(t>=S[k]-.05)i=k;const u=t-(i?S[i]-.05:0);T=t;
  const mine=words.filter(x=>x[3]===i);let h=9;for(const q of words)if(t>=q[1]&&t-q[1]<h&&q[0].length>5)h=t-q[1];
  const hit=cl(1-u/.28),boom=cl(1-h/.25),sk=30*hit*hit+14*boom*boom,z=1+.14*hit*hit+.05*boom+.012*u;
  const at=s=>{const q=mine.find(x=>x[0].replace(/[¡¿.,:;!?]/g,'').toLowerCase()===s);return q?q[1]:1e9};
  const op=P.mouth[Math.round(t*30)]||0,o={m:op>.5?'A':'E',op,brow:8*boom,tilt:.04*Math.sin(t*3),mood:'smile'};
  g.fillStyle='#1668d8';g.fillRect(0,0,1080,1920);g.save();g.translate(540+sk*Math.sin(t*97),960+sk*Math.cos(t*83));g.rotate(.02*boom);g.scale(z,z);g.translate(-540,-960);
  g.drawImage(SKY,420,0,1080,1080,0,840,1080,1080);cloud(200,160,.8,'#fff','#c3dcf6');cloud(900,720,.7,'#fff4e6','#cfd6ee');
  const dim=a=>{g.fillStyle=`rgba(25,10,55,${a})`;g.fillRect(-100,-100,1280,2120)};
  if(i===0){dim(.15);sneaker(330,830,1.3*slam(u-.1),-.16);for(let k=0;k<3;k++)person(690+k*150,1010+(k%2)*60,.6*slam(u-.3-k*.1),k,false);me(540,1700,1.15,{...o,mood:'doubt',R:GEST.think,lx:Math.sin(t*4)});
    T_('$20',540,250,240,'#7ee04a',slam(u),-.05);T_('¿ZAPATILLAS',540,450,100,'#fff',slam(t-at('zapatillas')+.1),-.03);T_('O COMIDA?',540,570,100,'#ffd814',slam(t-at('comida')+.1),.03)}
  if(i===1){me(560,1660,1.3,{...o,mood:'wow',R:GEST.fist,lx:-.6});bubble(540,480,1.15*slam(u-.05),'#f59a35',dreamArt);T_('¡DE OFERTA!',540,1330,130,'#fff',slam(t-at('oferta')),-.05)}
  if(i===2){dim(.4);me(250,1700,.95,{...o,mood:'sad',R:GEST.chest,lx:1});person(760,1620,1.5*slam(u-.1),0,false);T_('NO HA COMIDO',540,400,120,'#fff',slam(t-at('comido')),-.05);T_('EN TODO EL DÍA',540,560,120,'#ffd814',slam(t-at('todo')),-.05)}
  if(i===3){dim(.3);folk(S[3],t,false);me(540,1030,.82,{...o,mood:'sad',R:GEST.chest});T_('SON 10 PERSONAS',540,250,110,'#ffd814',slam(u-.05),-.03);T_('Y SOLO $20',540,400,110,'#ff5a4f',slam(t-at('solo')),.03)}
  if(i===4){dim(.25);me(540,1700,1.3,{...o,mood:'doubt',R:GEST.think,lx:1});T_('¿ALCANZA?',540,360,170,'#ffd814',slam(u),-.05);T_('TE VAS A',540,1330,120,'#fff',slam(t-at('te')),.03);T_('SORPRENDER',540,1460,130,'#ff5a4f',slam(t-at('sorprender')),.03)}
  if(i===5){dim(.3);me(540,1720,1.2,{...o,mood:'smile',R:GEST.point});T_('MIRA EL VIDEO',540,260,120,'#fff',slam(u),-.03);T_('COMPLETO',540,400,150,'#ffd814',slam(u-.25),-.03);T_('¿TÚ QUÉ HARÍAS?',540,560,100,'#7ee04a',slam(t-at('tú')),.03)}
  g.restore();
  const k0=mine.filter(x=>t>=x[1]).length-1;if(k0>=0&&t<mine[mine.length-1][2]+.25){const a=Math.floor(k0/2)*2,s=mine.slice(a,a+2).map(x=>x[0].toUpperCase()).join(' ');T_(s,540,i===4?1610:1520,88,P.who[i]==='t'?'#ffd814':'#5ee7ff',1)}
  if(h<.14&&i){g.fillStyle=`rgba(255,216,20,${.2*(1-h/.14)})`;g.fillRect(0,0,1080,1920)}
  if(u<.3&&i){for(let k=0;k<5;k++){g.save();g.translate(lp(-500,1700,out(u/.3))+k*80-200,960);g.rotate(.35);g.globalAlpha=1-u/.3;g.fillStyle=['#e11d2e','#ffd814','#fff','#7c3aed','#111'][k];g.fillRect(-32,-1300,64,2600);g.restore()}}
  if(u<.1&&i){g.fillStyle=`rgba(255,255,255,${1-u/.1})`;g.fillRect(0,0,1080,1920)}
  g.save();g.globalAlpha=.8;g.strokeStyle='#ffd814';g.lineWidth=14;g.strokeRect(10,10,1060,1900);g.restore()};
'''
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=br.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.path.abspath('index.html')); pg.add_script_tag(content=JS); pg.evaluate('P=>setup(P)',P)
    def fr(t):
        r=pg.evaluate('t=>{draw(t);return c.toDataURL("image/jpeg",.9)}',t); assert not errs,errs; return base64.b64decode(r.split(',')[1])
    for i in range(len(S)): open(f'v{i}.jpg','wb').write(fr((st[i+1] if i+1<len(S) else END)-.25))
    subprocess.run('ffmpeg -v error -y -i v%d.jpg -vf scale=360:-1,tile=3x2 -frames:v 1 vtest.png',shell=True,check=True)
    ff=subprocess.Popen('ffmpeg -v error -y -f image2pipe -r 30 -i - -i short.wav -c:v libx264 -preset medium -b:v 3500k -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 160k -shortest -movflags +faststart ../tom-short.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(n): ff.stdin.write(fr(i/F))
    ff.stdin.close(); assert ff.wait()==0; br.close()
print('dur',round(END,1))
