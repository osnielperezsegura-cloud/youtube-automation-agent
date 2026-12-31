"""PDF del storyboard: vineta + frase narrada. Uso: python3 tablero_pdf.py CARPETA GUION.txt SALIDA.pdf"""
import sys,re,html,os
from playwright.sync_api import sync_playwright
D=os.path.abspath(sys.argv[1]); L=open(sys.argv[2]).read().strip().split('\n')
# por escena: vineta -> primeras palabras de su trozo
C={1:[('1a',''),('1b','Llevas cinco'),('1c','Y mañana')],2:[('2a',''),('2b','Te fuiste tú')],3:[('3a',''),('3b','El viejo te'),('3c','Hasta que'),('3d','Y le gritaste')],4:[('4a',''),('4b','A los tres'),('4c','Habrías')],5:[('5a',''),('5b','Y la última')],6:[('6a',''),('6b','Abre un ojo'),('6c','Se enciende')],7:[('7a',''),('7b','Él levanta'),('7c','Y cuando')],8:[('8a',''),('8b','Y la puerta'),('8c','«¡Mi abuelo'),('8d','Con la barba')],9:[('9a',''),('9b','Y deja de'),('9c','Quieres')],10:[('10a',''),('10b','Se acabó'),('10c','Corres')],11:[('11a',''),('11b','Cada noche. Más')],12:[('12b',''),('12c','Y corre'),('12a','Detrás')],13:[('13','')],14:[('14a',''),('14b','«Te tenía'),('14c','Miras al viejo')],15:[('15a',''),('15b','Le da la vuelta'),('15c','Y alguien')]}
T='Gancho|Quién es Mateo|El repuesto|El refresco|El cuaderno|Ramona|El tercer plato|La puerta|«Eras tú»|El charco|La última página|El timbre|El abrazo|La mesa|El cuarto plato'.split('|')
assert len(L)==15
H='';tot=0
for n in range(1,16):
    t=L[n-1]; pos=[t.index(a) if a else 0 for _,a in C[n]]+[len(t)]; assert pos==sorted(pos),n
    for i,(v,_) in enumerate(C[n]):
        H+=f'<div class=b>{f"<h2>{n}. {T[n-1]}</h2>" if i==0 else ""}<img src="file://{D}/v_{v}.jpg"><p><b>{v}</b> {html.escape(t[pos[i]:pos[i+1]].strip())}</p></div>'; tot+=1
P='''<meta charset=utf-8><style>@page{size:148mm 210mm;margin:9mm}body{font:13px/1.45 sans-serif;color:#1c1430;margin:0}h1{font-size:25px;margin:0 0 6px}h2{font-size:16px;margin:0 0 5px;color:#a01034}.b{break-inside:avoid;margin:0 0 13px}img{width:100%;border-radius:7px;display:block}p{margin:5px 0 0}b{background:#1c1430;color:#fff;border-radius:4px;padding:0 5px;font-size:11px}</style>'''
P+=f'<h1>¿Volverías a casa después de 5 años?</h1><p style="margin-bottom:14px">Storyboard de «Mateo». {tot} dibujos y el texto que se narra con cada uno. Son cuadros fijos: en el video se mueven y llevan subtítulos, golpes y sonido.</p>'+H
open(D+'/doc.html','w').write(P)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None); q=b.new_page(); q.goto(f'file://{D}/doc.html'); q.wait_for_function('[...document.images].every(i=>i.complete&&i.naturalWidth)'); q.pdf(path=sys.argv[3],prefer_css_page_size=True,print_background=True)
print(tot,'dibujos')
