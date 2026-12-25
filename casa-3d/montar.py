"""Une los fotogramas de salida/f/ con los rotulos -> salida/casa-recorrido.mp4 (1080x1920, listo para Reels)."""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
from blender_casa import ROTULOS, INT, FIN, TOTAL, FPS, SAL
FU = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
T = [(0, 'Del plano a la casa'), (3, 'Levantamos las paredes'), (5.2, 'Colocamos los muebles'), (14, 'Paredes a su altura'),
     (16, 'Ponemos el techo'), (18.8, 'Entramos a la casa')] + [(INT + s, n) for s, n in ROTULOS] + [(FIN, '5 cuartos, sala, cocina,\nbaño y lavadora')]
ent, fil, prev = [], ['[0]scale=1080:1920:flags=lanczos[v0]'], 'v0'
for i, (s, texto) in enumerate(T):
    fin = T[i + 1][0] if i + 1 < len(T) else TOTAL
    im = Image.new('RGBA', (1080, 1920)); d = ImageDraw.Draw(im); f = ImageFont.truetype(FU, 60)
    x0, y0, x1, y1 = d.multiline_textbbox((540, 330), texto, font=f, anchor='mm', align='center')
    d.rounded_rectangle((x0 - 42, y0 - 28, x1 + 42, y1 + 28), 40, fill=(20, 26, 42, 215))
    d.multiline_text((540, 330), texto, font=f, anchor='mm', align='center', fill='white')
    p = os.path.join(SAL, f'r{i:02d}.png'); im.save(p); ent += ['-i', p]
    fil.append(f"[{prev}][{i + 1}]overlay=enable='gte(t,{s})*lt(t,{fin})'[v{i + 1}]"); prev = f'v{i + 1}'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(SAL, 'f', '%05d.jpg'), *ent,
    '-filter_complex', ';'.join(fil), '-map', f'[{prev}]', '-r', '30', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
    os.path.join(SAL, 'casa-recorrido.mp4')], check=True)
