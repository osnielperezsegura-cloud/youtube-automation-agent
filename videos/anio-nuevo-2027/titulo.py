"""Genera el titulo final como PNG transparente 1080x1920: python titulo.py salida.png"""
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
mask = Image.new('L', (W, H), 0)
draw = ImageDraw.Draw(mask)
for text, y, width in (('¡FELIZ AÑO', 330, 900), ('2027!', 500, 620)):
    size = 40
    while ImageFont.truetype(FONT, size + 2).getlength(text) <= width:
        size += 2
    draw.text((W / 2, y), text, font=ImageFont.truetype(FONT, size), fill=255, anchor='mm')

# degradado dorado de arriba abajo
grad = Image.new('RGB', (1, H))
stops = [(220, (255, 249, 214)), (340, (255, 205, 84)), (410, (214, 140, 30)),
         (420, (255, 249, 214)), (520, (255, 205, 84)), (600, (214, 140, 30))]
for y in range(H):
    a = max((s for s in stops if s[0] <= y), default=stops[0])
    b = min((s for s in stops if s[0] >= y), default=stops[-1])
    k = 0 if a[0] == b[0] else (y - a[0]) / (b[0] - a[0])
    grad.putpixel((0, y), tuple(round(p + (q - p) * k) for p, q in zip(a[1], b[1])))
grad = grad.resize((W, H))

out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
shadow = mask.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(16))
out.paste((12, 6, 20, 255), (0, 6), shadow.point(lambda v: int(v * .85)))
edge = mask.filter(ImageFilter.MaxFilter(7))
out.paste((90, 44, 6, 255), (0, 0), edge)
out.paste(grad.convert('RGBA'), (0, 0), mask)
out.save(sys.argv[1])
