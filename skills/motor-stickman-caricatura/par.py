import base64,json,os,subprocess,sys,time
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
def part(k,a,b):
    d=json.load(open('P.json')); t0=time.time()
    with sync_playwright() as p:
        br=p.chromium.launch(); pg=br.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+os.path.abspath('index.html')); pg.evaluate('P=>load(P)',d['P'])
        ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -r 30 -i - -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p part{k:02}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(a,b):
            r=pg.evaluate('t=>{draw(t);return c.toDataURL("image/jpeg",.92)}',i/30); assert not errs,errs
            ff.stdin.write(base64.b64decode(r.split(',')[1]))
            if i%30==0: print(f'parte {k}: {i-a}/{b-a} {time.time()-t0:.0f}s',flush=True)
        ff.stdin.close(); assert ff.wait()==0; br.close()
if __name__=='__main__':
    n=json.load(open('P.json'))['n']; N=16
    cuts=[n*k//N for k in range(N+1)]
    with ProcessPoolExecutor(max(2,os.cpu_count())) as ex: list(ex.map(part,range(N),cuts[:-1],cuts[1:]))
    open('list.txt','w').write(''.join(f"file 'part{k:02}.mp4'\n" for k in range(N)))
    subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i list.txt -i mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart'.split()+[json.load(open('historia.json',encoding='utf-8'))['salida']],check=True)
    print('LISTO',flush=True)
