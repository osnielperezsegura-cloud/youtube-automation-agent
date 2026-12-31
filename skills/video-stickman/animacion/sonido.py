"""Musica y efectos sinteticos (sin samples de terceros) mezclados bajo la voz."""
import sys,json,re,wave,subprocess,numpy as np
D=sys.argv[1]; SR=48000; J=json.load(open(D+'/tiempos.json')); P=J['partes']; N=int(J['total']*SR); R=np.random.default_rng(4)
lim=lambda s:re.sub(r'\W','',s.lower())
def T(b,w,n=1): return [a for a,_,x in P[b]['pal'] if lim(x)==w][n-1]
fx=np.zeros(N); mu=np.zeros(N)
def pon(d,t,x,g=1):
    i=int(max(0,t)*SR); x=x[:max(0,N-i)]; d[i:i+len(x)]+=x*g
tt=lambda d:np.arange(int(d*SR))/SR
def ruido(d,lo,hi):
    f=np.fft.rfft(R.normal(size=int(d*SR))); k=np.fft.rfftfreq(int(d*SR),1/SR); f[(k<lo)|(k>hi)]=0; x=np.fft.irfft(f,int(d*SR)); return x/np.abs(x).max()
def splash(): t=tt(.7); return ruido(.7,500,6000)[:len(t)]*np.exp(-t*7)*np.minimum(1,t*80)+.5*np.sin(2*np.pi*(180*t-60*t*t))*np.exp(-t*12)
def chof(): t=tt(.35); f=260+340*np.sin(np.pi*t/.35)**2; return (.7*np.sin(2*np.pi*np.cumsum(f)/SR)+.5*ruido(.35,300,2500)[:len(t)])*np.sin(np.pi*t/.35)**.7
def pop(): t=tt(.12); return np.sin(2*np.pi*(400*t+2600*t*t))*np.exp(-t*28)
def golpe(): t=tt(.5); return np.sin(2*np.pi*(95*t-50*t*t))*np.exp(-t*9)+.35*ruido(.5,200,3000)[:len(t)]*np.exp(-t*25)
def campana(f=1318): t=tt(1.6); return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*(3+m)) for m,a in((1,.6),(2,.25),(3.01,.12)))
def tic(): t=tt(.05); return np.sin(2*np.pi*2100*t)*np.exp(-t*110)
def motor(d): t=tt(d); return (np.sign(np.sin(2*np.pi*(46+4*np.sin(t*9))*t))*.3+.6*np.sin(2*np.pi*58*t)+.25*ruido(d,60,400)[:len(t)])*np.minimum(1,t*5)*np.minimum(1,(d-t)*4)
pon(fx,.54,splash(),.5)
for q in(T(0,'billete'),T(1,'tom'),T(1,'una'),T(2,'solo'),T(4,'alguien'),T(5,'julio'),T(5,'hija'),T(5,'lo')): pon(fx,q,pop(),.3)
pon(fx,T(2,'oferta'),campana(1046),.25)
for n in(1,2): pon(fx,T(4,'chof',n),chof(),.5)
pon(fx,T(6,'estrella'),campana(1318),.22); pon(fx,T(6,'la'),campana(1318),.25); pon(fx,T(6,'la')+.18,campana(1760),.25)
for k in range(5): pon(fx,P[7]['ini']-.1+k*.5,tic(),.5)
a=T(7,'bajar'); x=ruido(1.4,150,1800)*(.6+.4*np.sign(np.sin(np.arange(int(1.4*SR))/SR*2*np.pi*14))); pon(fx,a,x,.16)
pon(fx,T(7,'enciende'),motor(P[8]['ini']-T(7,'enciende')),.22)
pon(fx,T(8,'suyo'),campana(1568),.18); pon(fx,T(8,'cierra')+.25,golpe(),.6); pon(fx,T(8,'julio',2),motor(1.3),.16)
ini=P[9]['ini']-.1; d=J['total']-ini; ll=ruido(d,900,7000); t=tt(d)[:len(ll)]; pon(fx,ini,ll*np.minimum(1,t*2)*np.minimum(1,(d-t)/1.2),.05)
pon(fx,T(9,'pisas')-.05+.42,splash(),.5); pon(fx,T(9,'estrella')+.3,campana(1318),.25); pon(fx,T(9,'sonríes'),campana(1568),.2)
def nota(m,d=1.4):
    f=440*2**((m-69)/12); t=tt(d); return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)*np.exp(-t*5)+.15*np.sin(6*np.pi*f*t)*np.exp(-t*9))*np.exp(-t*3)*np.minimum(1,t*200)
A={'C':(48,60,64,67),'Am':(45,57,60,64),'F':(41,57,60,65),'G':(43,55,59,62),'Em':(40,55,59,64)}
def tramo(a,b,ac,p,g):
    k=0
    while a+k*p<b:
        n=A[ac[(k//8)%len(ac)]]; pon(mu,a+k*p,nota(n[(0,1,2,3,2,1,3,2)[k%8]]+(12 if k%8 else 0)),g*(1.2 if k%8==0 else .8)); k+=1
I=[p['ini'] for p in P]
tramo(0,I[3]-.3,['C','G','Am','F'],.25,.5); tramo(I[3],T(3,'pero'),['F','G'],.17,.5); tramo(T(3,'pero'),I[4]-.2,['Am'],.36,.4)
tramo(I[4],I[5]-.3,['C','F'],.25,.45); tramo(I[5],I[6]-.2,['Am','F','C','G'],.36,.42); tramo(I[6],I[7]-.2,['Em','Am'],.42,.35)
tramo(I[7],T(8,'y')-.1,['Am'],.18,.45); tramo(T(8,'creo'),I[9]-.2,['F','G'],.34,.4); tramo(I[9],J['total']-1.6,['Am','F','C','G','C'],.32,.5)
v=np.fromfile(D+'/voz.f32',np.float32).astype(float)[:N]; v=np.pad(v,(0,N-len(v))); v/=np.abs(v).max()
e=np.convolve(np.abs(v),np.ones(SR//5)/(SR//5),'same'); duck=1-.55*np.clip(e/.06,0,1)
m=v*.85+fx*(.55+.45*duck)*.6+mu*duck*.16; m*=np.minimum(1,(N-np.arange(N))/(.8*SR)); m=np.tanh(m*1.05); m*=.93/np.abs(m).max()
with wave.open(D+'/bruto.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/bruto.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2',D+'/audio.wav'],check=True)
