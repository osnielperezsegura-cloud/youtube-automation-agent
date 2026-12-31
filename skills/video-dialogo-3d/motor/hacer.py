"""Motor de Elena y Jesus (vertical u horizontal). Uso: python3 hacer.py CARPETA HISTORIA datos|test SEG...|full
HISTORIA: carpeta dentro de historias/ o la ruta de una carpeta propia, con historia.py y tomas.js.
CARPETA (privada, fuera del repositorio): duo.png, voz.f32 y tiempos.json (de voz.py) e imagenes/*.png|jpg (de escenario.py u otras).
Reutiliza ../../video-stickman/agresivo (golpes, transiciones, subtitulos, cartel y sonido)."""
import sys,os,json,base64,glob,subprocess
AQUI=os.path.dirname(os.path.abspath(__file__)); D=os.path.abspath(sys.argv[1]); H=sys.argv[2]; H=os.path.abspath(H) if os.path.exists(H+'/historia.py') else f'{AQUI}/historias/{H}'
if sys.argv[3]=='datos':
    import cv2,numpy as np
    sys.path.insert(0,AQUI+'/../personajes'); a=sys.argv; sys.argv=[a[0],D]; import duo; sys.argv=a
    r=D+'/duo_recorte.png'
    if not os.path.exists(r) or os.path.getmtime(r)<os.path.getmtime(D+'/duo.png'): cv2.imwrite(r,np.clip(duo.matte(),0,255).astype(np.uint8))
    b=lambda p:base64.b64encode(open(p,'rb').read()).decode(); rad=np.pi/180; mk=duo.MK
    dj=dict(src='data:image/png;base64,'+b(r),boca=[v for k in 'ej' for v in([mk[k][0],mk[k][1],mk[k][2]*rad,mk[k][3]],[mk[k][5],mk[k][6],0,0])],pe=list(mk['e'][4]),pj=list(mk['j'][4]),ojos=[[x,y,d*rad,w,h,q] for k in 'ej' for x,y,d,w,h,q in duo.EYES[k]])
    im={}
    for p in sorted(glob.glob(D+'/imagenes/*.*')):
        n,e=os.path.splitext(os.path.basename(p)); e=e.lower()
        if e in('.png','.jpg','.jpeg','.webp'): im[n]=f"data:image/{ {'.png':'png','.webp':'webp'}.get(e,'jpeg')};base64,"+b(p)
    open(D+'/activos.js','w').write('window.DUO='+json.dumps(dj)+';\nwindow.IMGS='+json.dumps(im)+';\n'); open(D+'/fuentes.css','w').write("@font-face{font-family:Anton;src:url(data:font/woff2;base64,"+b(AQUI+'/fuentes/anton.woff2')+")}")
    print('imagenes:',', '.join(im) or 'ninguna (se usa el cielo dibujado)')
sys.exit(subprocess.run([sys.executable,AQUI+'/../../video-stickman/agresivo/hacer.py',D,H]+sys.argv[3:],env=dict(os.environ,MODULOS=f'{AQUI}/duo.js:{AQUI}/escena.js',PREVIOS='activos.js',CSS='fuentes.css')).returncode)
