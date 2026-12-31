"""Sonido por defecto de Elena y Jesus. En historia.py:  from base import *
Lee de la historia: ACORDES (opcional) y EFECTOS=[(parte,'palabra',n,'efecto',volumen)]; efectos: moneda papel pling magia impacto pop latido silencio."""
import numpy as np
def crea(EFECTOS=(),BPM=100,ACORDES=('F','C','Dm','Bb'),TENSO=()):
    def sonido(H,S):
        X,T,END,tomas,golpes,fx,mu=(H[k] for k in('X','T','END','tomas','golpes','fx','mu')); pon,pling,impacto,whoosh,kick,hat,snare,bajo,cuerdas,ruido,tt,riser,popp,latido=(S[k] for k in('pon','pling','impacto','whoosh','kick','hat','snare','bajo','cuerdas','ruido','tt','riser','pop','latido'))
        A=dict(F=(87.3,174.6,220,261.6),C=(130.8,196,261.6,329.6),Dm=(73.4,146.8,220,293.7),Bb=(116.5,174.6,233.1,293.7),Am=(110,220,261.6,329.6),G=(98,196,246.9,293.7),Em=(82.4,164.8,196,246.9))
        lim=[s['t'] for s in tomas]+[END]; calma=[(lim[i],lim[i+1]) for i,s in enumerate(tomas) if s['calma']]; tenso=[(X[i],lim[[s['id'] for s in tomas].index(i)+1]) for i in TENSO]; sil=[T(p,w,n) for p,w,n,e,*_ in EFECTOS if e=='silencio']
        den=lambda t,L:any(a<=t<z for a,z in L); b=60/BPM; t=0; k=0
        while t<END-.2:
            ac=A[ACORDES[(k//4)%len(ACORDES)]]
            if not den(t,calma) and not den(t,tenso):
                pon(mu,t,kick(),.42); pon(mu,t+b/2,hat(),.12); pon(mu,t+.75*b,hat(),.06)
                if k%2: pon(mu,t,snare(),.16)
                pon(mu,t,bajo(ac[0],b*.8),.14)
            if not den(t,tenso):
                for z in range(4): pon(mu,t+z*b/4,pling(ac[1+(k+z)%3]*2,.7),.05 if not den(t,calma) else .035)
            if k%4==0: d=min(b*4+.5,END-t); pon(mu,t,cuerdas(d,ac,.35,.4),.26)
            t+=b; k+=1
        for a,z in tenso:
            pon(mu,a,cuerdas(z-a+.2,A['Dm'],.2,.2,7),.36); q=a
            while q<z: pon(fx,q,latido(),.6); pon(fx,q+.16,latido(),.4); q+=.8
        for s in tomas[1:]:
            if s['tr']!='corte': pon(fx,s['t']-.24,whoosh(),.24 if not s['calma'] else .1)
            if not s['calma']: pon(fx,s['t'],impacto(),.18)
        for q in golpes: pon(fx,q,impacto(),.28); pon(fx,q-.2,whoosh(.24),.12)
        def papel(): u=tt(.35); return ruido(.35,1800,9000)*(.5+.5*np.sin(2*np.pi*23*u))*np.exp(-u*6)
        for p,w,n,e,*g in EFECTOS:
            q=T(p,w,n); g=g[0] if g else .25
            if e=='moneda': [pon(fx,q+j*.13,pling(f,.8),g) for j,f in enumerate((2637,3951,3136))]
            elif e=='magia': [pon(fx,q+j*.06,pling(f,2),g) for j,f in enumerate((523,659,784,1047,1319))]
            elif e=='silencio': i=int(q*S['SR']); mu[i:i+int(.9*S['SR'])]*=.04
            else: pon(fx,q,dict(papel=papel,pling=lambda:pling(1319),impacto=impacto,pop=popp,latido=latido)[e](),g)
    return sonido
