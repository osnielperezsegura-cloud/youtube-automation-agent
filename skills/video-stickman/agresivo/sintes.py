"""Sintetizadores de musica y efectos (48 kHz)."""
import numpy as np
SR=48000
R=np.random.default_rng(4)
tt=lambda d:np.arange(int(d*SR))/SR
def pon(d,t,x,g=1):
    i=int(max(0,t)*SR); x=x[:max(0,len(d)-i)]; d[i:i+len(x)]+=x*g
def ruido(d,lo,hi):
    m=int(d*SR); f=np.fft.rfft(R.normal(size=m)); k=np.fft.rfftfreq(m,1/SR); f[(k<lo)|(k>hi)]=0; x=np.fft.irfft(f,m); return x/np.abs(x).max()
def kick(): u=tt(.32); return np.sin(2*np.pi*(46*u+110*(1-np.exp(-u*32))/32))*np.exp(-u*11)
def snare(): u=tt(.2); return ruido(.2,900,9000)*np.exp(-u*22)+.5*np.sin(2*np.pi*190*u)*np.exp(-u*20)
def hat(): u=tt(.05); return ruido(.05,7000,16000)*np.exp(-u*80)
def bajo(f,d): u=tt(d); return np.tanh(3*np.sin(2*np.pi*f*u)+.6*np.sin(4*np.pi*f*u))*np.exp(-u*3)*np.clip(u*120,0,1)*np.clip((d-u)*60,0,1)
def impacto(): u=tt(1.1); return np.sin(2*np.pi*(36*u+70*(1-np.exp(-u*16))/16))*np.exp(-u*4)+ruido(1.1,200,5000)*np.exp(-u*26)*.5
def whoosh(d=.34): u=tt(d); return ruido(d,500,7000)*np.sin(np.pi*(u/d)**1.6)**2
def riser(d): u=tt(d); return (ruido(d,800,9000)*.5+np.sin(2*np.pi*(110*u+320*u*u/d))*.35)*(u/d)**2.5
def pling(f,d=1.3): u=tt(d); return sum(a*np.sin(2*np.pi*f*m*u)*np.exp(-u*(3.5+m)) for m,a in((1,.6),(2,.25),(3.01,.12)))
def pop(): u=tt(.12); return np.sin(2*np.pi*(400*u+2800*u*u))*np.exp(-u*28)
def splash(): u=tt(.9); return ruido(.9,400,7000)*np.exp(-u*5.5)*np.minimum(1,u*90)+.6*np.sin(2*np.pi*(190*u-70*u*u))*np.exp(-u*11)
def chof(): u=tt(.4); f=230+380*np.sin(np.pi*u/.4)**2; return (.8*np.sin(2*np.pi*np.cumsum(f)/SR)+.6*ruido(.4,300,3000))*np.sin(np.pi*u/.4)**.7
def motor(d): u=tt(d); return (np.sign(np.sin(2*np.pi*(46+4*np.sin(u*9))*u))*.3+.6*np.sin(2*np.pi*58*u)+.25*ruido(d,60,400))*np.minimum(1,u*5)*np.minimum(1,(d-u)*4)
def cuerdas(d,ns,at=.5,re=.6,tr=0):
    u=tt(d); x=np.zeros_like(u)
    for f in ns:
        for q in(-.004,0,.0045):
            for h in range(1,6): x+=np.sin(h*2*np.pi*f*(1+q)*u)/h**1.5
    e=np.clip(u/at,0,1)*np.clip((d-u)/re,0,1); return x*e*(1 if not tr else .6+.4*np.sin(2*np.pi*tr*u))/(3*len(ns))
def latido(): u=tt(.24); return np.sin(2*np.pi*50*u)*np.exp(-u*16)
