"""Material para los agentes de revision (ver skills/revision-retencion.md). Sirve para largos y shorts, de cualquier estilo.
Uso: python3 revision.py CARPETA VIDEO.mp4
Crea CARPETA/revision/: hoja_N.jpg (cuadros con su tiempo: cada 2 s; en videos de hasta 90 s, cada 0,5 s) y datos.txt
(duracion, volumen, negros e imagenes congeladas; guion y ritmo si la carpeta tiene P.json)."""
import glob,json,os,re,subprocess,sys
W,V=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]); R=W+'/revision'; os.makedirs(R,exist_ok=True); [os.remove(x) for x in glob.glob(R+'/hoja_*.jpg')]
i=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:format=duration','-of','json',V],capture_output=True,text=True,check=True).stdout); D=float(i['format']['duration']); A,H=i['streams'][0]['width'],i['streams'][0]['height']
fps,an,ti=(2 if D<=90 else .5),(384 if A>H else 216),('5x6' if A>H else '8x4')
F=lambda *k:subprocess.Popen(['ffmpeg','-nostdin','-hide_banner',*k],stderr=subprocess.PIPE,text=True)
h=F('-v','error','-y','-i',V,'-vf',f"fps={fps}:start_time=0,scale={an}:-2,drawtext=font=DejaVu Sans:text='%{{pts\\:hms}}':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.8,tile={ti}",'-q:v','4',R+'/hoja_%d.jpg')
m=F('-i',V,'-vf','scale=320:-2,blackdetect=d=0.2:pix_th=0.05,freezedetect=n=0.0005:d=1.5','-af','ebur128=peak=true','-f','null','-')
eh,em=h.communicate()[1],m.communicate()[1]; assert h.returncode==0 and m.returncode==0,eh+em[-800:]
vol=re.findall(r'I:\s+(-?[\d.]+) LUFS',em); fallos=re.findall(r'black_start:\S+ black_end:\S+|freeze_start: \S+|freeze_duration: \S+',em)
cab=[f'VIDEO {A}x{H}, {D:.1f} s, un cuadro cada {1/fps:g} s, volumen {vol[-1] if vol else "sin audio"} LUFS (objetivo -14)','Negros o congelados: '+('; '.join(fallos) or 'ninguno'),'']
if not os.path.exists(W+'/P.json'): open(R+'/datos.txt','w').write('\n'.join(cab+['Sin P.json: dar tambien a los agentes el guion con tiempos.'])); print(R); sys.exit()
P=json.load(open(W+'/P.json')); w=P['words']; mm=lambda t:f'{int(t//60)}:{t%60:04.1f}'; o=['GUION (bloque | inicio | frase)']; f=[]
for i,x in enumerate(w):
    f.append(x)
    if x[0].rstrip('»').endswith(('.','?','!',':')) or i==len(w)-1 or w[i+1][3]!=x[3]: o.append(f"{x[3]} | {mm(f[0][1])} | "+({'N':'NARRADOR: ','T':'TOM: '}.get(P['quien'][x[3]],'') if 'quien' in P else '')+' '.join(q[0] for q in f)); f=[]
t=[a['t'] for a in P['tomas']]+[P['END']]; o.append('\nRITMO CADA 10 s')
for a in range(0,int(P['END']),10):
    b=min(a+10,P['END']); h=sum(max(0,min(x[2],b)-max(x[1],a)) for x in w)
    o.append(f"{mm(a)}-{mm(b)}: {sum(a<=x[1]<b for x in w)} palabras, {sum(a<=q<b for q in t[:-1])} tomas, {sum(a<=q<b for q in P['golpes'])} golpes, {b-a-h:.1f} s sin voz, toma mas larga {max(t[i+1]-t[i] for i in range(len(t)-1) if t[i]<b and t[i+1]>a):.1f} s")
open(R+'/datos.txt','w').write('\n'.join(cab+o)); print(R)
