"""Reel vertical 1080x1920 con musica original, a partir de los fotogramas de salida/f/.
Uso: python reel.py plano.jpg [prueba]"""
import os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); SAL = os.path.join(AQUI, 'salida')
W, H, FPS = 1080, 1920, 30
FU = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
AM, BL, OS = (255, 205, 60), (255, 255, 255), (18, 24, 40)
# (duracion, segundo de origen, velocidad, texto con *palabras clave*, tarjeta)
# duraciones en multiplos de 0.5 s: los cortes caen en el pulso (120 bpm)
ESC = [
 (2.5, None, 0, '¿Y si este *plano* fuera\nuna casa de *verdad*?', ''),
 (2.0, 1.6, 1.9, 'Primero, las *paredes*', ''),
 (3.0, 5.2, 2.9, '¡Caen los *muebles*!', ''),
 (1.5, 15.6, 1.3, '¡Y el *techo*!', ''),
 (2.5, 19.2, 1.7, '¿*Entramos*?', ''),
 (2.0, 24.9, 1.25, 'La *sala*', ''),
 (2.0, 40.3, 1.25, 'La *cocina*', ''),
 (1.5, 34.3, 1.25, 'Cuarto', '1 de 5'), (1.5, 59.3, 1.25, 'Cuarto', '2 de 5'), (1.5, 47.3, 1.25, 'Cuarto', '3 de 5'),
 (1.5, 53.8, 1.25, 'Cuarto', '4 de 5'), (1.5, 64.6, 1.25, 'Cuarto', '5 de 5'),
 (2.0, 70.2, 1.25, 'El *baño*', ''),
 (2.5, 74.1, 1, '*5 cuartos*, sala,\ncocina, baño y lavadora', ''),
 (3.0, 76.6, 1, '¿Qué le *cambiarías*?\nTe leo en los *comentarios*', ''),
]
TOTAL = sum(e[0] for e in ESC)

def rotulo(texto, tam=76, fondo=OS + (225,)):
    f = ImageFont.truetype(FU, tam); med = ImageDraw.Draw(Image.new('RGBA', (9, 9)))
    lineas = [l.split('*') for l in texto.split('\n')]
    while max(sum(med.textlength(p, font=f) for p in l) for l in lineas) > 860:
        tam -= 2; f = ImageFont.truetype(FU, tam)
    an = [sum(med.textlength(p, font=f) for p in l) for l in lineas]; alto = int(tam * 1.3)
    im = Image.new('RGBA', (int(max(an)) + 100, alto * len(lineas) + 60)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), 44, fill=fondo)
    for k, l in enumerate(lineas):
        x = (im.width - an[k]) / 2
        for j, p in enumerate(l):
            d.text((x, 30 + alto * (k + .5)), p, font=f, fill=AM if j % 2 else BL, anchor='lm'); x += med.textlength(p, font=f)
    return im
def tarjeta(t):
    f = ImageFont.truetype(FU, 92); im = Image.new('RGBA', (420, 170)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 419, 169), 44, fill=AM + (255,)); d.text((210, 85), t, font=f, fill=OS, anchor='mm'); return im
ROT = [(rotulo(e[3]), tarjeta(e[4]) if e[4] else None) for e in ESC]

def pegar(im, r, y, t):
    p = min(1, t / 0.22); z = 1 + 2.7 * (p - 1) ** 3 + 1.7 * (p - 1) ** 2   # entra con rebote
    if z <= 0.05: return
    q = r.resize((max(1, int(r.width * z)), max(1, int(r.height * z))), Image.BILINEAR)
    im.paste(q, (W // 2 - q.width // 2, y - q.height // 2), q)

plano = Image.open(sys.argv[1]).convert('RGB').crop((55, 105, 1255, 1530))
def fotograma(t):
    ini = 0
    for i, e in enumerate(ESC):
        if t < ini + e[0] - 1e-6 or i == len(ESC) - 1: break
        ini += e[0]
    u = t - ini; dur, src, vel = e[:3]
    if src is None:
        im = Image.new('RGB', (W, H), BL); z = 0.86 + 0.10 * u / dur
        q = plano.resize((int(W * z), int(W * z * plano.height / plano.width)), Image.LANCZOS)
        im.paste(q, (W // 2 - q.width // 2, 1090 - q.height // 2))
    else:
        n = min(int((src + u * vel) * 24) + 1, 1848); ruta = os.path.join(SAL, 'f', f'{n:05d}.jpg')
        if not os.path.exists(ruta):
            if 'prueba' not in sys.argv: raise SystemExit(f'falta el fotograma {n}')
            im = Image.new('RGB', (W, H), (90, 90, 90))
        else:
            f = Image.open(ruta).convert('RGB'); z = 1 + 0.10 * max(0, 1 - u / 0.25) ** 2   # golpe de zoom en el corte
            a, b = f.width / z, f.height / z
            im = f.resize((W, H), Image.LANCZOS, box=((f.width - a) / 2, (f.height - b) / 2, (f.width + a) / 2, (f.height + b) / 2))
        if u < 0.1: im = Image.blend(im, Image.new('RGB', (W, H), BL), 0.6 * (1 - u / 0.1))
    r, tj = ROT[i]; pegar(im, r, 380, u if i else 1)
    if tj: pegar(im, tj, 565, u - 0.08 if u > 0.08 else 0)
    ImageDraw.Draw(im).rectangle((0, H - 10, int(W * t / TOTAL), H), fill=AM)
    return im

def musica(ruta):
    sr = 44100; N = int(sr * TOTAL); a = np.zeros(N + sr * 2); rng = np.random.default_rng(3)
    def pon(s, x, v):
        i = int(s * sr)
        if i < N: a[i:i + len(x)] += x[:len(a) - i] * v
    tt = lambda d: np.arange(int(sr * d)) / sr
    k = tt(.28); bombo = np.sin(2 * np.pi * (48 * k + 9 * (1 - np.exp(-k * 32)))) * np.exp(-k * 13)
    h = tt(.05); hat = np.diff(rng.standard_normal(len(h) + 1)) * np.exp(-h * 90)
    c = tt(.16); palma = np.diff(rng.standard_normal(len(c) + 1)) * np.exp(-c * 28)
    nota = lambda m: 440 * 2 ** ((m - 69) / 12)
    def pluck(m, d=.42):
        x = tt(d); f = nota(m); return sum(np.sin(2 * np.pi * f * j * x) / j ** 1.6 * np.exp(-x * (6 + 3 * j)) for j in (1, 2, 3, 4)) * np.minimum(1, x * 300)
    def bajo(m, d=.24):
        x = tt(d); return np.tanh(2 * np.sin(2 * np.pi * nota(m) * x)) * np.exp(-x * 5) * np.minimum(1, x * 200)
    ac = [(57, 60, 64, 67), (53, 57, 60, 64), (48, 55, 60, 64), (55, 59, 62, 67)]   # Am7 F C G
    arp = [0, 2, 1, 3, 2, 1, 3, 2]
    for b in range(int(TOTAL * 2)):
        s = b * .5; A = ac[(b // 4) % 4]; lleno = s >= 2.5
        for j in (0, 1): pon(s + j * .25, pluck(A[arp[(b * 2 + j) % 8]] + 12), .16)
        if b % 4 == 0:
            for m in A: pon(s, pluck(m, 1.6), .09)
        if lleno and s < TOTAL - .5:
            pon(s, bombo, .6); pon(s + .25, hat, .07); pon(s + .25, bajo(A[0] - 24), .2); pon(s + .375, bajo(A[0] - 24, .12), .13)
            if b % 2: pon(s, palma, .12)
    s = 0
    for d, *_ in ESC[:-1]:     # soplido antes de cada corte
        s += d; x = tt(.3); r = np.convolve(rng.standard_normal(len(x)), np.ones(6) / 6, 'same'); pon(s - .3, r * (x / .3) ** 2, .16)
    a = a[:N]; a[-int(sr * .8):] *= np.linspace(1, 0, int(sr * .8)); a = np.tanh(a * 1.1); a *= .85 / np.abs(a).max()
    with wave.open(ruta, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a * 32767).astype('<i2').tobytes())

if 'prueba' in sys.argv:
    hoja = Image.new('RGB', (8 * 216, 2 * 384)); s = 0
    for i, e in enumerate(ESC):
        hoja.paste(fotograma(s + e[0] * .6).resize((216, 384)), (i % 8 * 216, i // 8 * 384)); s += e[0]
    hoja.save(os.path.join(SAL, 'm.jpg')); print(TOTAL)
else:
    wav = os.path.join(SAL, 'musica.wav'); musica(wav)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-i', wav, '-af', 'loudnorm=I=-14:TP=-1.5', '-c:v', 'libx264', '-preset', 'fast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-b:a', '192k',
        '-shortest', '-movflags', '+faststart', os.path.join(SAL, 'casa-reel.mp4')], stdin=subprocess.PIPE)
    for n in range(int(TOTAL * FPS)): p.stdin.write(fotograma(n / FPS).tobytes())
    p.stdin.close(); sys.exit(p.wait())
