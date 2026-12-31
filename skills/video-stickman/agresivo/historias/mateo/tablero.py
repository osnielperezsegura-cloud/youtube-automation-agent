"""Storyboard de Mateo. Uso: python3 tablero.py CARPETA [ID...] -> CARPETA/v_ID.jpg y CARPETA/hoja_N.jpg"""
import sys,os,subprocess,base64
from playwright.sync_api import sync_playwright
D=os.path.abspath(sys.argv[1]); A=os.path.dirname(os.path.abspath(__file__)); R=A+'/../..'; os.makedirs(D,exist_ok=True)
h=lambda f:open(f'{R}/{f}').read()
tom=subprocess.run(['node',R+'/../../../personajes/tom/pose.js','fuente'],capture_output=True,text=True,check=True).stdout
a=h('arte.js'); k=a.index('\n',a.index('var g='))
js='window.ANCHO=1920;window.ALTO=1080;\n'+a[:k+1]+tom+'\n'+a[k+1:]+h('motor.js')+h('historias/cuaderno/arte.js')+h('historias/cuaderno/tomas.js')
js=js+h('historias/mateo/arte.js')+h('historias/mateo/tablero.js')
open(D+'/film.js','w').write(js); open(D+'/index.html','w').write('<meta charset=utf-8><body style="margin:0"><canvas id=c width=1920 height=1080></canvas><script src=film.js></script>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None); q=b.new_page(); q.on('pageerror',lambda e:print('ERROR',e)); q.goto(f'file://{D}/index.html')
    q.evaluate("()=>load({words:[],mouth:[['M',0]],tomas:[],golpes:[],END:9,bpm:100})"); ids=q.evaluate('()=>VIN.map(v=>v[0])')
    for i,n in enumerate(ids):
        if len(sys.argv)>2 and n not in sys.argv[2:]: continue
        try: q.evaluate('i=>vin(i)',i)
        except Exception as e: print(n,str(e)[:200]); continue
        open(f'{D}/v_{n}.jpg','wb').write(base64.b64decode(q.evaluate("()=>c.toDataURL('image/jpeg',.9)").split(',')[1]))
print(len(ids),'vinetas')
