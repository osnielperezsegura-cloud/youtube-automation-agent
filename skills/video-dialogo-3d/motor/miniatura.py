"""Miniatura con Elena y Jesus. Uso: python3 miniatura.py CARPETA DIBUJO.js SALIDA.jpg [1920x1080|1080x1920]
CARPETA ya preparada con "hacer.py ... datos". DIBUJO.js usa las mismas piezas que tomas.js: fondo3, duo, luces3, grito, obj, libre..."""
import sys,json,base64,re,subprocess
from playwright.sync_api import sync_playwright
D,JS,OUT=sys.argv[1:4]; W,H=(sys.argv[4] if len(sys.argv)>4 else '1920x1080').split('x'); f=re.sub(r'^.*\n',f'window.ANCHO={W};window.ALTO={H};\n',open(D+'/film.js').read(),count=1)
open(D+'/mini.js','w').write(f+'\nwindow.MINI=()=>{T=1;g.setTransform(1,0,0,1,0,0);'+open(JS).read()+'\n;return c.toDataURL("image/png")};')
open(D+'/mini.html','w').write(open(D+'/index.html').read().replace('src=film.js','src=mini.js').replace(re.search(r'width=\d+ height=\d+',open(D+'/index.html').read())[0],f'width={W} height={H}'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if __import__('os').path.exists('/opt/pw-browsers/chromium') else p.chromium.launch(); q=b.new_page(); q.goto('file://'+__import__('os').path.abspath(D)+'/mini.html'); q.evaluate('P=>load(P)',json.load(open(D+'/P.json'))); d=q.evaluate('MINI()'); b.close()
r=subprocess.run(['ffmpeg','-v','error','-y','-i','-','-vf','scale=1280:-2' if int(W)>int(H) else 'scale=1080:-2','-q:v','2',OUT],input=base64.b64decode(d.split(',')[1])); sys.exit(r.returncode)
