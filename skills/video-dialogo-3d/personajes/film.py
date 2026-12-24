"""Video "A mi NADIE me mira" (31 s, 1080x1920). Plantilla: copiar y cambiar textos, planos y tiempos.
CARPETA necesita: duo.png, plaza.jpg, group3d.jpg (fondo verde), a1.mp3 ... a7.mp3. Antes: python3 duo.py CARPETA
Uso: python3 film.py CARPETA test   (fotogramas t1..t3.png)
     python3 film.py CARPETA full   (elena_y_jesus.mp4, unos 4 minutos)"""
import numpy as np, cv2, math, subprocess, sys, wave, os
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
import duo; from duo import J, key
cv2.setNumThreads(1)
W,H,F=1080,1920,30
FT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SR=44100
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).copy()
V=[load(J+f'a{i}.mp3') for i in range(1,8)]
T0=2.4; G=[.3,.35,.3,.35,.45,.35,0]; ST=[];t=T0
for v,gp in zip(V,G): ST.append(t); t+=len(v)/SR+gp
END=t+1.5; N=int(END*F)
WHO='ejejjej'
def env(v):
    n=int(len(v)/SR*F); e=np.array([np.sqrt(np.mean(v[int(i*SR/F):int((i+1)*SR/F)+1]**2)+1e-12) for i in range(n)])
    e=np.clip(e/np.percentile(e,92),0,1.1); e=np.where(e<.12,0,e)**.8
    return np.clip(np.convolve(np.r_[e,0,0],[.2,.6,.2],'same'),0,1)
EV=[env(v) for v in V]
def mouths(t):
    r={'e':0,'j':0}
    for i in range(7):
        k=int((t-ST[i])*F)
        if 0<=k<len(EV[i]): r[WHO[i]]=float(EV[i][k])
    return r
sm=lambda x:float(np.clip(x,0,1)**2*(3-2*np.clip(x,0,1)))
def pop(x): 
    x=np.clip(x/.32,0,1); return float(1+2.2*(x-1)**3+1.2*(x-1)**2) if x>0 else 0
def A():
    global SRC,BG,BGB,GR,VIG,DUST,RAY
    SRC=np.load(J+'duo.npy')
    p=cv2.imread(J+'plaza.jpg'); BG=cv2.resize(p,(1200,2150),interpolation=cv2.INTER_AREA).astype(np.float32)
    BGB=cv2.GaussianBlur(BG,(0,0),13); BG=cv2.GaussianBlur(BG,(0,0),3.2)
    GR=key(J+'group3d.jpg')
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); r=np.hypot((xx-W/2)/W,(yy-H/2)/H*.9); VIG=(1-np.clip(r-.33,0,1)*.95)[...,None]
    rs=np.random.RandomState(4); DUST=rs.rand(46,5)
    th=np.arctan2(xx-W*.72,yy+260); RAY=np.clip(np.sin(th*17)*.5+.5*np.sin(th*31+1),0,1)*np.clip(1-yy/1500,0,1)
def over(im,o,x=0,y=0):
    h,w=o.shape[:2]; x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,im.shape[1]),min(y+h,im.shape[0])
    if x1<=x0 or y1<=y0: return
    c=o[y0-y:y1-y,x0-x:x1-x]; a=c[...,3:]/255; im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-a)+c[...,:3]*a
def back(t,z,blur,dx=0):
    X=(np.arange(W)-W/2)/z+600+dx+6*math.sin(t*.3); Y=(np.arange(H)-H/2)/z+1090
    return cv2.remap(BGB if blur else BG,*np.meshgrid(X.astype(np.float32),Y.astype(np.float32)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def pil(d):
    a=np.array(d); return np.dstack([a[...,2],a[...,1],a[...,0],a[...,3]]).astype(np.float32)
_c={}
def bubble(txt,hi,dark,size=54,tail=None):
    k=(txt,dark,size,tail)
    if k in _c: return _c[k]
    f=ImageFont.truetype(FT,size); L=txt.split('\n'); lh=int(size*1.32); w=int(max(f.getlength(l) for l in L))+90; h=lh*len(L)+62
    d=Image.new('RGBA',(w+30,h+80)); q=ImageDraw.Draw(d)
    q.rounded_rectangle((15,22,w+15,h+16),46,fill=(0,0,0,70))
    c=(255,250,238,255) if not dark else (122,20,32,255)
    if tail is not None: tx=int(tail*w); q.polygon([(tx-26,h-4),(tx+34,h-4),(tx+(14 if tail>.5 else -6),h+58)],fill=c)
    q.rounded_rectangle((15,8,w+15,h+2),46,fill=c)
    for i,l in enumerate(L):
        x=15+w/2-f.getlength(l)/2
        for wd in l.split(' '):
            b=wd.strip('¡!¿?.,…'); col=((255,205,90) if dark else (214,38,50)) if b in hi else ((255,248,235) if dark else (40,28,30))
            q.text((x,34+i*lh),wd,font=f,fill=col); x+=f.getlength(wd+' ')
    _c[k]=pil(d); return _c[k]
def label(txt,size,fill,stroke=0,sc=(60,10,20)):
    k=(txt,size,fill,stroke)
    if k not in _c:
        f=ImageFont.truetype(FT,size); w=int(f.getlength(txt))+2*stroke+20; d=Image.new('RGBA',(w,int(size*1.35)+2*stroke))
        ImageDraw.Draw(d).text((10+stroke,stroke),txt,font=f,fill=fill,stroke_width=stroke,stroke_fill=sc); _c[k]=pil(d)
    return _c[k]
def put(im,o,cx,cy,s=1,rot=0,a=1):
    if s<=.03 or a<=0: return
    h,w=o.shape[:2]; R=int(math.hypot(w,h)*s/2)+3
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,s); M[:,2]+=(R-w/2,R-h/2)
    pm=o.copy(); pm[...,:3]*=pm[...,3:]/255
    q=cv2.warpAffine(pm,M,(2*R,2*R),flags=cv2.INTER_LINEAR if s>.6 else cv2.INTER_AREA)
    al=q[...,3:]/255*a; x=int(cx-R);y=int(cy-R)
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+2*R,W),min(y+2*R,H)
    if x1<=x0 or y1<=y0: return
    im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-al[y0-y:y1-y,x0-x:x1-x])+q[y0-y:y1-y,x0-x:x1-x,:3]*a
def heart():
    if 'h' not in _c:
        n=240; yy,xx=np.mgrid[0:n,0:n]/n*2.7-1.35; yy=-yy+.12; f=(xx**2+yy**2-1)**3-xx**2*yy**3
        a=cv2.GaussianBlur((f<0).astype(np.float32),(0,0),1.5); sh=np.clip(.72+.34*yy+.9*np.exp(-((xx+.45)/.22)**2-((yy-.55)/.17)**2),0,1.6)[...,None]
        _c['h']=np.dstack([np.clip(np.array([78,48,238.])*sh+np.clip(sh-1,0,1)*180,0,255),a*255]).astype(np.float32)
    return _c['h']
def hearts(im,t,n,seed,cx,cy,sp,up,s0=.3):
    rs=np.random.RandomState(seed)
    for a,b,c,d in rs.rand(n,4):
        p=(t*(.28+.2*d)+a)%1; put(im,heart(),cx+(b-.5)*sp+22*math.sin(t*2+a*9),cy-p*up,s0*(.45+.8*c)*min(1,p*6),14*math.sin(t*2.4+b*8),min(1,(1-p)*3)*min(1,t*3))
def group(im,t,z,cx,feet,push=0,hop=1):
    """z: screen px per source px"""
    X,Y=np.meshgrid((np.arange(W)-cx)/z+1024,(np.arange(H)-feet)/z+1900); X=X.astype(np.float32);Y=Y.astype(np.float32)
    hgt=np.clip((1900-Y)/1600,0,1); dy=0;dx=0
    for c,s,ph,am in((330,210,0,24),(930,220,1.2,7),(1400,210,2.1,24),(1850,220,3.6,28)):
        w=np.exp(-((X-c)/s)**4); dy=dy+w*am*hop*abs(math.sin(t*4.4+ph))*hgt; dx=dx+w*(12 if am>9 else 17)*math.sin(t*2.2+ph)*hgt**1.5
    o=cv2.remap(GR,X+dx,Y+dy,cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    sh=np.zeros((H,W),np.float32)
    for c,w in((200,230),(980,190),(1330,240),(1860,260)): cv2.ellipse(sh,(int(cx+(c-1024)*z),int(feet-20*z)),(int(w*z),int(46*z)),0,0,360,.5,-1)
    im*=1-cv2.GaussianBlur(sh,(0,0),14)[...,None]; over(im,o)
def people(im,t,cam,anger,glow,**kw):
    z,fx,fy,sx,sy=cam; X,Y=np.meshgrid((np.arange(W)-sx)/z+fx,(np.arange(H)-sy)/z+fy); m=mouths(t)
    b=lambda o,p:max(0,1-abs(((t+o)%p)-.1)/.1)
    shake=anger*m['e']*3.2
    st=dict(t=t,anger=anger,em=m['e'],jm=m['j']*.68,eb=b(0,3.7) if m['e']<.5 else 0,jb=b(1.3,4.1),
      eh=(3*math.sin(t*1.7)+shake*math.sin(t*53),-7*m['e']+2*math.sin(t*2.3)),jh=(3*math.sin(t*1.2+1),6*m['j']+2*math.sin(t*1.5)),hand=16*m['j']*math.sin(t*6)-4)
    st.update(kw); o=duo.render(SRC,X,Y,st)
    if glow>0:
        a=cv2.GaussianBlur(cv2.resize(o[...,3].astype(np.float32),(W//4,H//4)),(0,0),16); a=cv2.resize(a,(W,H))[...,None]/255*glow
        im[:]=255-(255-im)*(1-np.clip(a*np.array([.30,.52,.72]),0,1))
        c=np.exp(-(((np.arange(W)-((660-fx)*z+sx))/(420*z))**2)[None]-(((np.arange(H)-((230-fy)*z+sy))/(430*z))**2)[:,None])[...,None]
        im[:]=255-(255-im)*(1-np.clip(c*glow*np.array([.28,.42,.55]),0,1))
    np.clip(im,0,255,im); over(im,o.astype(np.float32))
def lerp(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
WIDE=(1.0,543,1448,540,1920); EL=(1.75,372,385,500,980); JE=(1.55,655,250,545,900); TWO=(1.32,520,330,540,900)
def frame(n):
    t=n/F; s=ST; anger=1-sm((t-s[4]-.8)/1.6); glow=0
    cutA=s[0]+2.12; cutB=s[0]+3.72
    if t<T0:                                  # titulo
        z=.53+.04*sm(t/T0); im=back(t,1.05+.05*t/T0,0); hearts(im,t+.5,18,3,540,1250,1000,800); group(im,t,z,540,1640)
        k=pop(t-.15); put(im,label('¡A mí NADIE',104,(255,255,255),12),540,250,k,-2); put(im,label('me mira!',132,(255,205,60),13),540,400,pop(t-.4),-2)
    elif cutA<=t<cutB:
        k=(t-cutA)/1.6; im=back(t,1.3+.1*k,0); hearts(im,t,30,8,540,1400,1050,1150,.42); group(im,t,.92+.1*k,610,2010)
    else:
        if t<s[1]-.1: 
            k=sm((t-T0)/1.8) if t<cutA else 1; cam=lerp(WIDE,EL,k) if t<cutA else lerp(EL,(1.95,372,385,500,980),sm((t-cutB)/1))
        elif t<s[2]-.1: cam=lerp(JE,(1.68,655,250,545,900),(t-s[1])/2.3); glow=sm((t-s[1]+.1)/.6)
        elif t<s[3]-.1: cam=lerp((1.6,372,385,480,1060),(1.85,372,385,480,1060),sm((t-s[2])/2)); glow=.15
        elif t<s[4]-.2: cam=lerp(WIDE,(1.07,543,1448,540,1950),(t-s[3])/6); glow=.55
        elif t<s[5]-.1: cam=lerp((1.2,540,400,540,900),TWO,sm((t-s[4])/3.2)); glow=.8+.35*sm((t-s[4])/2)
        elif t<s[6]-.15:
            cam=lerp(EL,(1.6,372,385,480,1040),(t-s[5])/5); glow=.4
        else: cam=lerp((1.5,640,280,560,900),WIDE,sm((t-s[6]-.7)/2)); glow=.7
        im=back(t,1.12+.12*(cam[0]-1),1,(cam[1]-543)*.12); r=RAY[...,None]*(.12+.35*min(glow,1)); im+=r*np.array([110,190,255.])*.7
        jl={}
        if s[5]<=t<s[6]: hearts(im,t-s[5],34,5,540,1300,1080,1050,.42)
        if t>s[6]+1: hearts(im,t-s[6]-1,24,6,540,1300,1080,1000,.36)
        if s[6]<=t<s[6]+.8: jl=dict(jb=.55,jh=(4*math.sin(t*22),5*math.sin(t*26)))
        people(im,t,cam,anger,glow,**jl)
        if anger>.5 and (T0+.3<t<s[1]-.1 or s[2]<t<s[3]-.1):
            for i in range(3):                # vapor de enojo
                p=((t*1.5+i/3)%1); q=np.zeros((160,160,4),np.float32); cv2.circle(q,(80,80),46,(255,255,255,190),-1); q=cv2.GaussianBlur(q,(0,0),12); q[...,:3]=255
                hx,hy=(330-cam[1])*cam[0]+cam[3],(190-cam[2])*cam[0]+cam[4]
                for sg in(-1,1): put(im,q,hx+sg*(130+110*p),hy-40-150*p,.45+.7*p,0,(1-p)*.8)
    # globos
    def say(i,a,b,txt,hi,cx,cy,tail,size=56):
        if s[i]+a<=t<s[i]+b:
            o=bubble(txt,hi,WHO[i]=='j',size,tail); j=(3*math.sin(t*50) if WHO[i]=='e' and i<5 else 0); put(im,o,cx+j,cy,pop(t-s[i]-a))
    D=[len(v)/SR for v in V]
    say(0,0,2.12,'¡Señor,\nno es justo!',('justo',),540,235,.3,70); say(0,2.12,3.72,'¡A ella la\nmiran todos!',('todos',),540,215,None,68)
    say(0,3.72,D[0]+.2,'¡A mí, NADIE!',('NADIE',),540,235,.3,82)
    say(1,0,D[1]+.25,'Elena, yo te miro.',('miro',),540,235,.6,70)
    say(2,0,D[2]+.2,'¡Pero ella lleva ese\nvestido corto!',('vestido','corto'),540,235,.35,64)
    say(3,0,2.7,'Ella vale mucho,\ny tú también.',('mucho','tú','también'),540,150,.62,54); say(3,2.8,D[3]+.2,'Ninguna vale por las\nmiradas que recibe.',('Ninguna','miradas'),540,150,.62,54)
    say(4,0,D[4]+.4,'Yo te conocía antes de\nque nadie te mirara.',('conocía','antes'),540,235,.6,58)
    say(5,0,1.72,'Gracias, Señor…',('Gracias',),540,235,.3,70); say(5,1.76,D[5]+.2,'¿Y no me mandas uno\nguapo que también\nme mire?',('guapo',),540,225,.3,58)
    say(6,.85,D[6]+1.3,'Paciencia, Elena.',('Paciencia',),540,230,.6,70)
    if s[3]+.2<t<s[4]-.2:                      # contador
        u=t-s[3]-.2; br=s[3]+3.55; k=pop(u); d=max(0,t-br)
        for sg,nm,val,c in((-1,'ELLA',int(100*sm((u-.3)/1.1)),(60,60,220)),(1,'ELENA',0,(170,100,40))):
            key_=('card',nm,val)
            if key_ not in _c:
                w=Image.new('RGBA',(300,250)); q=ImageDraw.Draw(w); q.rounded_rectangle((4,4,296,246),34,fill=(255,250,240,245),outline=c[::-1]+(255,),width=9)
                for tx,sz,y,cl in((nm,40,20,(60,40,45)),(str(val),92,68,c[::-1]),('miradas',32,186,(90,70,75))):
                    f=ImageFont.truetype(FT,sz); q.text((150-f.getlength(tx)/2,y),tx,font=f,fill=cl)
                _c[key_]=pil(w)
            o=_c[key_]; cx,cy=540+sg*190,1590
            if d<=0: put(im,o,cx,cy,k,2*math.sin(t*3+sg))
            else:
                for qx in(0,1):
                    for qy in(0,1):
                        pc=np.zeros_like(o); ys,xs=slice(qy*125,qy*125+125),slice(qx*150,qx*150+150); pc[ys,xs]=o[ys,xs]
                        put(im,pc,cx+(qx-.5)*620*d,cy+(qy-.7)*300*d+1500*d*d,1,(qx-.5)*230*d+qy*50*d)
        if d<=0: put(im,label('números de ejemplo',28,(255,255,255),4,(40,20,20)),540,1748,1,0,min(1,u*3))
    for a,b,c,d,e in DUST:                     # polvo dorado
        x=(a*W+t*18*(c-.3)+25*math.sin(t*.7+b*9))%W; y=(b*H-t*26*(.4+d))%H; r=2+5*e; q=.35+.35*math.sin(t*2+a*12)
        x0,y0=int(x),int(y); R=int(r*3); xs=slice(max(0,x0-R),min(W,x0+R+1)); ys=slice(max(0,y0-R),min(H,y0+R+1))
        gy,gx=np.mgrid[ys,xs]; im[ys,xs]+=(np.exp(-((gx-x)**2+(gy-y)**2)/r**2)*q)[...,None]*np.array([90,180,255.])*.8
    im*=VIG
    if t>END-.5: im*=max(0,(END-t)/.5)
    return np.clip(im,0,255).astype(np.uint8)
def seg(a):
    i,n0,n1=a; A(); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',J+f'seg{i}.mp4'],stdin=subprocess.PIPE)
    for n in range(n0,n1): p.stdin.write(frame(n).tobytes())
    p.stdin.close(); assert p.wait()==0; return i
def audio():
    n=int(END*SR); o=np.zeros(n+SR); rs=np.random.RandomState(1)
    for v,s in zip(V,ST): a=int(s*SR); o[a:a+len(v)]+=v*.9
    def add(t,x,g): a=int(t*SR); o[a:a+len(x)]+=x*g
    def whoosh(d=.4):
        m=int(d*SR); x=np.convolve(rs.randn(m),np.ones(24)/24,'same'); return x*np.sin(np.pi*np.arange(m)/m)**2
    def bell(f,d=1.3): u=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*u)+.4*np.sin(2*np.pi*f*2.01*u))*np.exp(-u*4)*np.clip(u*200,0,1)
    for q in(.1,ST[0]+2.02,ST[0]+3.62,ST[2]-.2,ST[3]-.2): add(q,whoosh(),.35)
    for i,f in enumerate((659,784,988,1319)): add(ST[1]-.35+i*.09,bell(f),.06); add(ST[5]+.1+i*.09,bell(f*.75),.045); add(ST[6]+2.5+i*.1,bell(f),.06)
    m=int(.3*SR); add(ST[3]+3.55,rs.randn(m)*np.exp(-np.arange(m)/SR*18),.12)
    u=np.arange(len(o))/SR; pad=np.zeros(len(o)); t0=ST[1]-.4; L=3.2
    for k,ch in enumerate(((220,277.2,329.6),(185,220,277.2),(146.8,220,293.7),(164.8,246.9,329.6))*3):
        a=t0+k*L; e=np.clip((u-a)/.9,0,1)*np.clip((a+L+.9-u)/.9,0,1)
        if a<END: pad+=e*sum(np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*1.004*u) for f in ch)
    o+=pad*.011; o=o[:n]; o[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR)); o=np.clip(o,-1,1)
    with wave.open(J+'mix.wav','wb') as w: w.setparams((1,2,SR,0,'NONE','')); w.writeframes((o*32000).astype(np.int16).tobytes())
if __name__=='__main__':
    print('inicio voces',[round(x,2) for x in ST],'fin',round(END,2),N)
    if sys.argv[2]=='test':
        A(); T=[1.4,3.6,ST[0]+2.9,ST[0]+4.7,ST[1]+1.4,ST[2]+1.6,ST[3]+1.8,ST[3]+3.85,ST[4]+2.3,ST[5]+1.0,ST[5]+3.5,ST[6]+3.4]
        with Pool(4,A) as p: fr=p.map(frame,[int(x*F) for x in T])
        fr=[cv2.resize(f,(432,768),interpolation=cv2.INTER_AREA) for f in fr]
        cv2.imwrite(J+'t1.png',np.hstack(fr[:4]));cv2.imwrite(J+'t2.png',np.hstack(fr[4:8]));cv2.imwrite(J+'t3.png',np.hstack(fr[8:]))
    else:
        audio(); k=16; e=[N*i//k for i in range(k+1)]
        with Pool(4) as p: list(p.imap_unordered(seg,[(i,e[i],e[i+1]) for i in range(k)],chunksize=1))
        open(J+'l.txt','w').write(''.join(f"file 'seg{i}.mp4'\n" for i in range(k)))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',J+'l.txt','-i',J+'mix.wav','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',J+'elena_y_jesus.mp4'],check=True)
