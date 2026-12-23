"""Renderiza un video de dialogo desde un JSON. Uso: python3 -I render.py escena.json
Las rutas del JSON son relativas a la carpeta del JSON."""
import json, math, os, random, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, R = 720, 1280, 30, 44100
cfg_path = os.path.abspath(sys.argv[1]); base = os.path.dirname(cfg_path)
cfg = json.load(open(cfg_path, encoding='utf-8'))
path = lambda p: os.path.join(base, p)
FONT = subprocess.check_output(['fc-match', '-f', '%{file}', 'sans:bold']).decode()
font = lambda s: ImageFont.truetype(FONT, max(1, int(s)))

def cutout(file):
    """PNG transparente tal cual; si no, quita el fondo verde."""
    im = Image.open(path(file)).convert('RGBA')
    if im.getchannel('A').getextrema()[0] == 255:
        a = np.array(im).astype(np.float32)
        other = np.maximum(a[..., 0], a[..., 2]); excess = a[..., 1] - other
        a[..., 3] = np.clip((90 - excess) / 60, 0, 1) * 255
        a[..., 1] = np.where(excess > 0, other, a[..., 1])
        im = Image.fromarray(a.astype(np.uint8), 'RGBA')
        im.putalpha(im.getchannel('A').filter(ImageFilter.MinFilter(3)))
    return im.crop(im.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox())

def voice(file):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path(file), '-f', 'f32le', '-ac', '1', '-ar', str(R), '-'])
    x = np.frombuffer(raw, np.float32); n = R // FPS
    e = np.array([np.sqrt(np.mean(x[i:i + n] ** 2)) for i in range(0, max(1, len(x) - n), n)])
    return x, e / (e.max() or 1)

def back(p):
    p = max(0, min(1, p)); return 1 + 2.7 * (p - 1) ** 3 + 1.7 * (p - 1) ** 2

def garment(kind, color, size):
    s = size * 2; im = Image.new('RGBA', (s, s)); d = ImageDraw.Draw(im)
    if kind == 'pantalon':
        pts = [(.28, .06), (.72, .06), (.80, .94), (.57, .94), (.50, .40), (.43, .94), (.20, .94)]
    else:
        pts = [(.32, .12), (.42, .10), (.50, .18), (.58, .10), (.68, .12), (.94, .30), (.83, .46), (.72, .40),
               (.72, .90), (.28, .90), (.28, .40), (.17, .46), (.06, .30)]
    pts = [(x * s, y * s) for x, y in pts]; edge = tuple(int(v * .6) for v in color)
    d.polygon(pts, fill=tuple(color)); d.line(pts + [pts[0]], fill=edge, width=8, joint='curve')
    return im.resize((size, size), Image.LANCZOS)

PALETTE = [(64, 105, 190), (233, 84, 120), (245, 176, 35), (40, 160, 100), (240, 120, 40), (130, 90, 200), (230, 230, 235)]

def bubble(c, b, t):
    t -= b.get('at', 0)
    if t < 0: return
    size = b.get('size', 48); f = font(size); p = back(t / .25)
    lines = b['text'].split('\n'); d0 = ImageDraw.Draw(c)
    w = int(max(d0.textlength(l, font=f) for l in lines)) + 56; h = int(len(lines) * size * 1.3) + 36
    im = Image.new('RGBA', (w, h + 24)); d = ImageDraw.Draw(im)
    bg = tuple(b.get('bg', (255, 247, 236))); fg = tuple(b.get('color', (30, 25, 50)))
    hi = tuple(b.get('highlight_color', (215, 60, 40)))
    d.rounded_rectangle((0, 0, w, h), 24, fill=bg)
    if b.get('tail', True): d.polygon([(w / 2 - 18, h - 1), (w / 2 + 18, h - 1), (w / 2, h + 22)], fill=bg)
    marked = {m.strip('.,;:¡!¿?').lower() for m in b.get('highlight', [])}
    for i, line in enumerate(lines):
        x = (w - d.textlength(line, font=f)) / 2
        for word in line.split(' '):
            d.text((x, 18 + i * size * 1.3), word, font=f, fill=hi if word.strip('.,;:¡!¿?').lower() in marked else fg)
            x += d.textlength(word + ' ', font=f)
    im = im.resize((max(1, int(w * p)), max(1, int((h + 24) * p))), Image.LANCZOS)
    c.alpha_composite(im, (int(W / 2 - im.width / 2), int(b.get('y', 200) - im.height / 2)))

images = {}
def img(file):
    if file not in images: images[file] = cutout(file)
    return images[file]

background = lambda f: Image.open(path(f)).convert('RGBA').resize((W, H))
scenes, start = [], 0.0
for n, s in enumerate(cfg['scenes']):
    s['bg_im'] = background(s.get('background', cfg.get('background')))
    s['audio'] = voice(s['voice']) if s.get('voice') else None
    s['dur'] = s.get('duration') or len(s['audio'][0]) / R + .4
    s['start'] = start; start += s['dur']
    rng = random.Random(n + 4); fall = s.get('falling')
    s['pile'] = []
    for i in range(fall.get('count', 46) if fall else 0):
        size = rng.randint(190, 260)
        g = (img(rng.choice(fall['images'])).copy() if fall.get('images')
             else garment(rng.choice(['pantalon', 'camiseta']), rng.choice(PALETTE), size))
        g.thumbnail((size, size))
        s['pile'].append((rng.uniform(0, W), 1250 - (i // 12) * 75 + rng.uniform(-30, 30), g, rng.uniform(-110, 110), i * .035))
END = start

def frame(t):
    s = next((x for x in reversed(scenes_list) if t >= x['start']), scenes_list[0]); u = t - s['start']
    c = s['bg_im'].copy(); v = 0.0
    if s['audio'] is not None:
        e = s['audio'][1]; i = int((u - .1) * FPS); v = float(e[i]) if 0 <= i < len(e) else 0.0
    cards = s.get('cards')
    if cards:
        d = ImageDraw.Draw(c); d.rounded_rectangle((30, 70, 690, 520), 34, fill=(246, 240, 230, 245))
        step = 660 / len(cards)
        for i, card in enumerate(cards):
            at = card.get('at', .3 + i * .25)
            if u < at: continue
            x = 30 + step * (i + .5); k = back((u - at) / .3)
            g = (img(card['image']).copy() if card.get('image')
                 else garment(card.get('shape', 'pantalon'), card.get('color', PALETTE[i % 7]), 240))
            g.thumbnail((int(step - 20), 230))
            g = g.resize((max(1, int(g.width * k)), max(1, int(g.height * k))), Image.LANCZOS)
            c.alpha_composite(g, (int(x - g.width / 2), 120))
            d.text((x, 410), card.get('label', ''), font=font(36), fill=(30, 25, 50), anchor='mm')
            if card.get('value') and u >= card.get('value_at', 2 + i * .3):
                d.text((x, 475), card['value'], font=font(40), fill=(210, 60, 40), anchor='mm')
    for a in s.get('actors', []):
        talking = a.get('talking', False)
        level = v if talking else 0
        file = a['image']
        if talking and a.get('image_closed') and level < .25: file = a['image_closed']
        im = img(file); h = a.get('height', 900); w = im.width * h / im.height
        im = im.resize((max(1, int(w * (1 - .03 * level))), max(1, int(h * (1 + .045 * level)))), Image.LANCZOS)
        rot = math.sin(u * 45) * 1.8 * level if a.get('shake') else math.sin(u * 3) * 1.2
        im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
        enter = 1 - back(u / .4) if a.get('enter') else 0
        side = -1 if a.get('x', 360) < W / 2 else 1
        c.alpha_composite(im, (int(a.get('x', 360) + side * 450 * enter - im.width / 2), int(a.get('bottom', 1330) - im.height)))
    for x, y, g, rot, delay in s['pile']:
        p = (u - delay) / .55
        if p <= 0: continue
        p = min(1, p); g2 = g.rotate(rot + (1 - p) * 220, expand=True, resample=Image.BICUBIC)
        c.alpha_composite(g2, (int(x - g2.width / 2), int(-150 + (y + 150) * p * p - g2.height / 2)))
    d = ImageDraw.Draw(c)
    y = 150
    for i, line in enumerate(s.get('title', [])):
        size = (72 if i == 0 else 112) * back(u / .35)
        d.text((W / 2, y), line, font=font(size), fill=(255, 255, 255) if i == 0 else (255, 130, 80), anchor='mm',
               stroke_width=9, stroke_fill=(20, 20, 45))
        y += 105
    current = [b for b in s.get('bubbles', []) if u >= b.get('at', 0)]
    if current: bubble(c, max(current, key=lambda b: b.get('at', 0)), u)
    if s.get('note'): d.text((W - 24, 1262), s['note'], font=font(20), fill=(215, 215, 235), anchor='rs')
    if s['start'] > 0 and u < .1: c = Image.blend(c, Image.new('RGBA', c.size, 'white'), .55 * (1 - u / .1))
    return c.convert('RGB')

scenes_list = cfg['scenes']
mix = np.zeros(int(END * R) + R, np.float32)
def add(x, at, gain=1.0):
    i = max(0, int(at * R)); n = min(len(x), len(mix) - i); mix[i:i + n] += x[:n] * gain
noise = np.random.default_rng(1).standard_normal(int(.35 * R))
whoosh = (np.convolve(noise, np.ones(30) / 30, 'same') * np.sin(np.linspace(0, np.pi, len(noise))) ** 2).astype(np.float32)
for s in scenes_list:
    add(whoosh, s['start'] - .18, .8)
    if s['audio'] is not None: add(s['audio'][0], s['start'] + .1)
mix = np.clip(mix[:int(END * R)] / max(1, np.abs(mix).max()), -1, 1)
out = path(cfg.get('out', 'video.mp4'))
with tempfile.TemporaryDirectory() as tmp:
    wav = os.path.join(tmp, 'mix.wav')
    with wave.open(wav, 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(R); f.writeframes((mix * 32767).astype(np.int16).tobytes())
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-i', wav, '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p',
                          '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', str(R), '-c:a', 'aac', '-movflags', '+faststart', out],
                         stdin=subprocess.PIPE)
    for i in range(int(END * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close()
    if p.wait(): sys.exit('ffmpeg fallo')
print(out, round(END, 1), 's')
