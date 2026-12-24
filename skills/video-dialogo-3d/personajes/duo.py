"""Anima la imagen de Elena y Jesus (1086x1448, fondo blanco): boca, parpadeo, enojo, cabezas y mano.
Las coordenadas EYES, MOUTH y mood() son de ESA imagen; con otra imagen hay que medirlas de nuevo.
Uso: python3 duo.py CARPETA   (CARPETA contiene duo.png; crea duo.npy y las pruebas full.png, faces.png, faces2.png)"""
import numpy as np, cv2, math, os, sys
J=os.path.join(os.path.abspath(sys.argv[1] if len(sys.argv)>1 else '.'),'')
def key(path):
    a=cv2.imread(path).astype(np.float32); b,g,r=a[...,0],a[...,1],a[...,2]
    o=np.maximum(b,r); ex=g-o; al=np.clip((95-ex)/70,0,1)
    a[...,1]=np.minimum(g,o)
    al=cv2.erode(al,np.ones((3,3))); al=cv2.GaussianBlur(al,(3,3),0)
    return np.dstack([a,al*255])
def matte():
    a=cv2.imread(J+'duo.png').astype(np.float32); m=a.min(2); sat=a.max(2)-m
    cand=((m>228)&(sat<16)).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(cand,connectivity=4)
    H,W=m.shape; keep=np.zeros(n,bool)
    edge=np.unique(np.r_[l[0],l[:,0],l[:,-1]]); keep[edge]=True; keep[0]=False
    bg=keep[l]
    # gaps between curls: bright neutral blobs inside hair areas only
    hair=np.zeros_like(bg); hair[170:900,0:200]=1; hair[60:480,820:1000]=1; hair[380:720,540:640]=1
    for i in range(1,n):
        if not keep[i] and 6<st[i,4]<4000:
            x,y,w,h=st[i,:4]
            if hair[y+h//2,x+w//2]: bg|=(l==i)
    near=cv2.dilate(bg.astype(np.uint8),np.ones((5,5)))>0
    al=np.ones_like(m); al[near]=np.clip((250-m[near])/70,0,1); al[bg]=0
    al2=np.maximum(al,.02)[...,None]
    c=np.where((al<1)[...,None]&near[...,None],np.clip((a-255*(1-al2))/al2,0,255),a)
    return np.dstack([c,al*255]).astype(np.float32)
def g(x,y,cx,cy,sx,sy): return np.exp(-((x-cx)/sx)**2-((y-cy)/sy)**2)
def rot(x,y,cx,cy,deg):
    t=math.radians(deg);c,s=math.cos(t),math.sin(t);dx,dy=x-cx,y-cy
    return dx*c+dy*s,-dx*s+dy*c
def unrot(u,v,cx,cy,deg):
    t=math.radians(deg);c,s=math.cos(t),math.sin(t); return cx+u*c-v*s,cy+u*s+v*c
EYES={'e':[(329,364,-16,43,42,50),(427,334,-8,31,45,52)],'j':[(569,241,-20,32,31,39),(661,201,-22,32,32,40)]}
MOUTH={'e':((365,422),(453,390),[(365,422),(377,423),(390,422.5),(410,417),(430,409),(443,401),(453,390)],22,62),
       'j':((602,311),(697,266),[(602,311),(620,317),(640,315),(660,307),(680,293),(690,280),(697,266)],20,85)}
def mk(who):
    a,b,pts,lip,reach=MOUTH[who]; cx,cy=(a[0]+b[0])/2,(a[1]+b[1])/2; deg=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
    uv=[rot(np.float64(p[0]),np.float64(p[1]),cx,cy,deg) for p in pts]
    us=[u for u,_ in uv];vs=[v for _,v in uv]; pf=np.polyfit(us,vs,4)
    return cx,cy,deg,max(us),pf,lip,reach
MK={k:mk(k) for k in MOUTH}
def eye(x,y,spec,k):
    if k<=0: return
    cx,cy,deg,W,H,A=spec; bb=(abs(x-cx)<70)&(abs(y-cy)<70)
    if not bb.any(): return
    u,v=rot(x[bb],y[bb],cx,cy,deg); w=np.sqrt(np.clip(1-(u/W)**2,0,1)); s=k*.86*H*w; L=2.
    lo=-H+s; m=(v>-A)&(v<L)&(w>0); src=v.copy()
    up=m&(v<lo); src=np.where(up,-A+(v+A)/np.maximum(lo+A,1e-3)*(A-H),src)
    dn=m&(v>=lo); src=np.where(dn,L-(L-v)/np.maximum(L-lo,1e-3)*(L+H),src)
    x[bb],y[bb]=unrot(u,src,cx,cy,deg)
def lid(x,y,spec,k,col):
    cx,cy,deg,W,H,A=spec; W=W-5; u,v=rot(x,y,cx,cy,deg); w=np.sqrt(np.clip(1-(u/W)**2,0,1)); H2=H-(9 if col else 2)
    lo=-H2*w+k*(H2*w-3+7*w); f=np.clip(v+H2*w+1,0,1)*np.clip(lo-v+1,0,1)*np.clip(w*4,0,1)
    line=np.clip(3.2-np.abs(v-lo),0,1)*np.clip(w*4,0,1)
    return f if col else f*0,line*min(1,k*1.4),col,np.clip((v+H)/H,0,1)
def mouth(x,y,who,k):
    cx,cy,deg,W,pf,lip,reach=MK[who]; gap=np.zeros_like(x); dep=np.zeros_like(x)
    if k<=0.02: return gap,dep
    bb=(abs(x-cx)<130)&(abs(y-cy)<150)
    if not bb.any(): return gap,dep
    u,v=rot(x[bb],y[bb],cx,cy,deg); q=np.clip(u/W,-1,1); base=np.polyval(pf,np.clip(u,-W,W))
    D=(26 if who=='e' else 24)*k; prof=np.clip(1-q*q,0,1)**.65; d=D*prof
    jaw=D*.8*np.exp(-(u/(W*1.45))**4); line=base
    f=np.clip((v-line-d-lip)/22,0,1); sh=d*(1-f)+np.minimum(jaw,D)*f
    sh*=np.clip(1-(v-line-lip-reach*.55)/(reach*.75),0,1)
    below=v>=line+d
    gp=np.clip(v-line+.5,0,1)*np.clip(line+d-v+.5,0,1)*(np.abs(u)<W*.97)
    sv=np.where(below,np.maximum(v-sh,line+.5),v)
    gap[bb]=gp; dep[bb]=np.clip((v-line)/np.maximum(d,1),0,1)
    x[bb],y[bb]=unrot(u,sv,cx,cy,deg); return gap,dep
def mood(x,y,a,happy):
    """a=anger 0..1"""
    if a>0:
        def push(cx,cy,dx,dy,sx,sy):
            w=g(x,y,cx+dx,cy+dy,sx,sy)*a; x[...]-=dx*w; y[...]-=dy*w
        push(342,286,9,21,27,19); push(285,325,-1,-9,22,17)
        push(388,274,-6,17,23,15); push(424,272,3,-4,18,12)
        push(366,421,4,13,20,18); push(452,391,-2,14,18,18); push(412,402,0,-6,26,18)
def render(src,X,Y,st):
    x,y=X.astype(np.float64).copy(),Y.astype(np.float64).copy(); t=st['t']
    # life: breathing, heads, hand
    w=g(x,y,340,340,230,260); ex,ey=st.get('eh',(0,0)); x-=ex*w; y-=ey*w
    w=g(x,y,650,240,210,230); jx,jy=st.get('jh',(0,0)); x-=jx*w; y-=jy*w
    w=g(x,y,900,790,140,150); y-=st.get('hand',0)*w
    y-=2.2*math.sin(t*1.9)*np.clip((1300-y)/900,0,1)
    mood(x,y,st.get('anger',0),0)
    g1,d1=mouth(x,y,'e',st.get('em',0)); g2,d2=mouth(x,y,'j',st.get('jm',0))
    lids=[]
    if st.get('eb',0)>0: lids+=[lid(x,y,e,st['eb'],c) for e,c in zip(EYES['e'],((82,128,250),(88,132,246)))]
    if st.get('jb',0)>0: lids+=[lid(x,y,e,st['jb'],None) for e in EYES['j']]
    for e in EYES['j']: eye(x,y,e,st.get('jb',0))
    if st.get('squint'): 
        for e in EYES['e']: eye(x,y,e,st['squint'])
    o=cv2.remap(src,x.astype(np.float32),y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
    for gp,d in((g1,d1),(g2,d2)):
        if gp.any():
            col=np.dstack([25+45*d**2,14+40*d**2,52+130*d**2]); o[...,:3]=o[...,:3]*(1-gp[...,None])+col*gp[...,None]
    for f,l,c,q in lids:
        if c: o[...,:3]=o[...,:3]*(1-f[...,None])+(np.array(c,float)*(0.80+.2*q[...,None]))*f[...,None]
        o[...,:3]=o[...,:3]*(1-l[...,None])+np.array([12,14,28.])*l[...,None]
    if st.get('anger'):
        r=(g(X,Y,340,390,75,70)+g(X,Y,452,370,30,55))*st['anger']*.22
        r=np.clip(r,0,1)[...,None]; o[...,:3]=o[...,:3]*(1-r)+np.array([60,60,235.])*r
    return np.clip(o,0,255)
if __name__=='__main__':
    s=matte(); np.save(J+'duo.npy',s)
    bg=np.array([120,140,70.])
    def view(x0,y0,z,w,h,**st):
        X,Y=np.meshgrid(x0+np.arange(w)/z,y0+np.arange(h)/z); o=render(s,X,Y,dict(t=0,**st)); a=o[...,3:]/255
        return (o[...,:3]*a+bg*(1-a)).astype(np.uint8)
    cv2.imwrite(J+'full.png',view(0,0,.6,652,868))
    E=[dict(anger=1,squint=.12),dict(anger=1,em=.6,squint=.12),dict(anger=1,em=1,squint=.12),dict(em=.5),dict(em=1),dict(eb=1),]
    PJ=[dict(),dict(jm=.4),dict(jm=1),dict(jb=1),dict(jb=.6,jm=.6),dict(jm=.2)]
    r1=np.hstack([view(250,230,1.9,456,540,**k) for k in E[:3]]);r2=np.hstack([view(250,230,1.9,456,540,**k) for k in E[3:]])
    r3=np.hstack([view(500,100,1.4,456,460,**k) for k in PJ[:3]]);r4=np.hstack([view(500,100,1.4,456,460,**k) for k in PJ[3:]])
    cv2.imwrite(J+'faces.png',np.vstack([r1,r2])); cv2.imwrite(J+'faces2.png',np.vstack([r3,r4]))
