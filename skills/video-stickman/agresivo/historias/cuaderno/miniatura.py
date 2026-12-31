"""Miniaturas 1280x720. Uso: python3 miniatura.py CARPETA (despues de hacer.py CARPETA cuaderno guion)"""
import sys,json,base64,os,subprocess
from playwright.sync_api import sync_playwright
D=os.path.abspath(sys.argv[1]); A=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None); g=b.new_page(); g.on('pageerror',lambda e:print('ERROR',e)); g.goto(f'file://{D}/index.html'); g.evaluate('P=>load(P)',json.load(open(D+'/P.json'))); g.add_script_tag(path=A+'/miniatura.js')
    for k in 'ABC':
        g.evaluate('k=>mini(k)',k); open(f'{D}/m.png','wb').write(base64.b64decode(g.evaluate('()=>c.toDataURL()').split(',')[1]))
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/m.png','-vf','scale=1280:720:flags=lanczos','-q:v','2',f'{D}/miniatura {k}.jpg'],check=True)
