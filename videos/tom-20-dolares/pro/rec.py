import base64,json,os,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
def open_(p):
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if os.path.exists('/opt/pw-browsers/chromium') else p.chromium.launch(); pg=br.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.path.abspath('index.html')); d=json.load(open('P.json')); pg.evaluate('P=>load(P)',d['P']); return br,pg,errs,d
def frame(pg,errs,t):
    r=pg.evaluate('t=>{draw(t);return c.toDataURL("image/jpeg",.92)}',t); assert not errs,errs; return base64.b64decode(r.split(',')[1])
def part(a):
    k,a0,b=a
    with sync_playwright() as p:
        br,pg,errs,d=open_(p)
        ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -r 30 -i - -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p part{k:02}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(a0,b): ff.stdin.write(frame(pg,errs,i/30))
        ff.stdin.close(); assert ff.wait()==0; br.close()
if __name__=='__main__':
    if sys.argv[1]=='test':
        with sync_playwright() as p:
            br,pg,errs,d=open_(p); P=d['P']
            ts=[(P['S'][i+1] if i+1<len(P['S']) else P['END'])-.45 for i in range(len(P['S']))][7:]
            for i,t in enumerate(ts): open(f't{i}.jpg','wb').write(frame(pg,errs,t))
            br.close()
        subprocess.run('ffmpeg -v error -y -i t%d.jpg -vf scale=480:-1,tile=3x8 -frames:v 1 test.png',shell=True,check=True)
    else:
        n=json.load(open('P.json'))['n']; N=8; cuts=[n*k//N for k in range(N+1)]
        with ProcessPoolExecutor(4) as ex: list(ex.map(part,zip(range(N),cuts[:-1],cuts[1:])))
        open('list.txt','w').write(''.join(f"file 'part{k:02}.mp4'\n" for k in range(N)))
        subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i list.txt -i mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart ../tom-20-dolares-pro.mp4'.split(),check=True)
