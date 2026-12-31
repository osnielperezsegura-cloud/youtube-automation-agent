"""Un solo audio -> tiempos por palabra + pausas dramaticas. Escribe voz.f32 y tiempos.json"""
import json,re,difflib,subprocess,numpy as np
B=open('../guion.txt').read().strip().split('\n'); SR=48000
y=np.frombuffer(subprocess.run('ffmpeg -v error -i voz.mp3 -ac 1 -ar 48000 -f f32le -'.split(),capture_output=True).stdout,np.float32).copy()
R=json.load(open('oido.json')); L=lambda s:re.sub(r'[^\wáéíóúñü]','',s.lower())
A=[(w,i) for i,b in enumerate(B) for w in b.split()]; T=[None]*len(A)
for o,p,q,s,t in difflib.SequenceMatcher(None,[L(x[0]) for x in A],[L(w[2]) for w in R],autojunk=False).get_opcodes():
    if o=='equal':
        for k in range(q-p): T[p+k]=[R[s+k][0],R[s+k][1]]
    elif q>p:
        x0=R[s][0] if t>s else R[s-1][1]-.08; x1=R[t-1][1] if t>s else R[s][0]+.08; n=[len(L(A[k][0])) for k in range(p,q)]; c=x0
        for k,m in enumerate(n): d=(x1-x0)*m/sum(n); T[p+k]=[c,c+d]; c+=d
h=480; e=np.array([np.abs(y[k:k+h]).mean() for k in range(0,len(y),h)]); v=e>.008; mov=[]
for k in range(12,len(v)):
    if not(v[k] and not v[k-10:k].any() and v[k:k+6].sum()>=4): continue
    z=k
    while z>0 and not v[z-1]: z-=1
    x=k/100; den=[n for n in range(len(T)) if T[n][0]<z/100+.06 and T[n][1]>x+.03 and k-z>=14 and x-T[n][0]>.15]
    if den:
        n=den[-1]; mov.append((A[n][0],round(T[n][0],2),x)); T[n][0]=x
        if n: T[n-1][1]=min(T[n-1][1],z/100) if T[n-1][0]<z/100-.04 else T[n-1][1]
        continue
    j=min(range(len(T)),key=lambda n:abs(T[n][0]-x))
    if .03<abs(T[j][0]-x)<.6 and (j==0 or T[j-1][0]<x-.05) and x<T[j][1]-.03: T[j][0]=x
for k in range(len(T)-1): T[k][1]=max(T[k][0]+.04,min(T[k][1],T[k+1][0]))
mal=[(A[k][0],T[k],T[k+1]) for k in range(len(T)-1) if T[k][0]>=T[k+1][0]]; assert not mal,mal
print('recolocadas',len(mov),mov[:12])
# (bloque 1-15, palabra, aparicion, segundos): silencio extra antes de la palabra
X=[(1,'o',1,.35),(3,'era',2,.3),(4,'habrías',1,.3),(5,'no',1,.4),(7,'mateo',1,.9),(8,'y',1,.35),(9,'eras',1,.7),(9,'y',2,.6),(10,'se',1,.4),(11,'nunca',1,.5),(11,'cada',2,.6),(12,'un',1,.3),(12,'y',3,.7),(13,'no',1,.5),(14,'dios',1,.6),(15,'ese',1,.8),(15,'y',2,.9)]
X+=[(b,None,1,{10:.6,11:.7,12:.5,13:.5,14:2.9,15:.9}.get(b,.3)) for b in range(2,16)]
C={}
for b,w,n,s in X:
    I=[k for k,(q,i) in enumerate(A) if i==b-1 and (w is None or L(q)==w)]; k=I[n-1 if w else 0]; C[k]=C.get(k,0)+s
out=[];last=0;off=.25;N=[None]*len(A); nivel=[]
for k in range(len(A)):
    if k in C:
        a=int((T[k-1][1]-.12)*100); z=int((T[k][0]+.03)*100); c=a+int(np.argmin(np.convolve(e[a:z],np.ones(3)/3,'same'))); nivel.append((A[k][0],T[k][0],round(float(e[c]),4)))
        m=c*h; seg=y[last:m].copy(); f=240; seg[-f:]*=np.linspace(1,0,f); y[m:m+f]*=np.linspace(0,1,f); out+=[seg,np.zeros(int(C[k]*SR),np.float32)]; last=m; off+=C[k]
    N[k]=[round(T[k][0]+off,3),round(T[k][1]+off,3),A[k][0]]
out=np.concatenate([np.zeros(int(.25*SR),np.float32)]+out+[y[last:]]); fin=N[-1][1]+2.3; out=np.concatenate([out,np.zeros(max(0,int(fin*SR)-len(out)),np.float32)])[:int(fin*SR)]
P=[]
for i in range(15): p=[N[k] for k in range(len(A)) if A[k][1]==i]; P.append(dict(ini=p[0][0],fin=p[-1][1]+.1,pal=p))
out.tofile('voz.f32'); json.dump(dict(total=fin,partes=P),open('tiempos.json','w'),ensure_ascii=False)
print('total',round(fin,1),'cortes con ruido',[x for x in nivel if x[2]>.004]); print([round(p['ini'],1) for p in P])
