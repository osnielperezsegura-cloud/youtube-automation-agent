"""Prepara el material para los agentes de revision (ver skills/revision-retencion.md).
Uso: python3 revision.py CARPETA VIDEO.mp4   -> CARPETA/revision/datos.txt y hoja_N.jpg (un cuadro cada 2 s)"""
import json,os,subprocess,sys
W,V=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]); R=W+'/revision'; os.makedirs(R,exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',V,'-vf',"fps=1/2:start_time=0,scale=384:-2,drawtext=font=DejaVu Sans:text='%{pts\\:hms}':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.8,tile=5x6",'-q:v','4',R+'/hoja_%d.jpg'],check=True)
P=json.load(open(W+'/P.json')); w=P['words']; mm=lambda t:f'{int(t//60)}:{t%60:04.1f}'; o=['GUION (bloque | inicio | frase)']; f=[]
for i,x in enumerate(w):
    f.append(x)
    if x[0].rstrip('»').endswith(('.','?','!',':')) or i==len(w)-1 or w[i+1][3]!=x[3]: o.append(f"{x[3]} | {mm(f[0][1])} | "+' '.join(q[0] for q in f)); f=[]
t=[a['t'] for a in P['tomas']]+[P['END']]; o.append('\nRITMO CADA 10 s')
for a in range(0,int(P['END']),10):
    b=min(a+10,P['END']); h=sum(max(0,min(x[2],b)-max(x[1],a)) for x in w)
    o.append(f"{mm(a)}-{mm(b)}: {sum(a<=x[1]<b for x in w)} palabras, {sum(a<=q<b for q in t[:-1])} tomas, {sum(a<=q<b for q in P['golpes'])} golpes, {b-a-h:.1f} s sin voz, toma mas larga {max(t[i+1]-t[i] for i in range(len(t)-1) if t[i]<b and t[i+1]>a):.1f} s")
open(R+'/datos.txt','w').write('\n'.join(o)); print(R)
