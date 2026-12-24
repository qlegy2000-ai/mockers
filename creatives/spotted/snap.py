"""'Spotted in the wild' finish (owner 21 Dec, refs shirt_klik / the.shirtdealer):
phone-photo look + Snapchat-style caption bar.
python3 snap.py <in.png> <out.jpg> "<caption text>" "<emoji chars>" <bar_y_fraction>"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, out, text, emo, yf = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5])
import os
W, H = (1080, 1920) if os.environ.get('REEL') else (1080, 1350)
im = Image.open(src).convert('RGB').resize((W, H), Image.LANCZOS)
# phone look: tiny softness, a little noise, slightly lifted blacks
im = im if os.environ.get('REEL') else im.filter(ImageFilter.GaussianBlur(0.6))
a = np.asarray(im).astype(float)
a = a * 0.96 + 6 + np.random.default_rng(3).normal(0, 1.6 if os.environ.get('REEL') else 3.2, a.shape)
im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
# caption bar
FS = 34
font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', FS)
ef = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
glyphs = []
for ch in emo:
    g = Image.new('RGBA', (140, 140), (0, 0, 0, 0))
    ImageDraw.Draw(g).text((0, 0), ch, font=ef, embedded_color=True)
    g = g.crop(g.getbbox()); s = int(FS * 1.15) / g.height
    glyphs.append(g.resize((max(1, int(g.width * s)), int(FS * 1.15)), Image.LANCZOS))
tw = font.getlength(text + ' ')
total = tw + sum(g.width + 4 for g in glyphs)
bh = 60; y0 = int(H * yf)
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
d.rectangle([0, y0, W, y0 + bh], fill=(0, 0, 0, 120))
x = (W - total) / 2; ty = y0 + (bh - FS) / 2 - 4
d.text((x, ty), text, font=font, fill=(255, 255, 255, 255))
x += tw
for g in glyphs:
    ov.paste(g, (int(x), int(y0 + (bh - g.height) / 2)), g); x += g.width + 4
im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
im.save(out, quality=95)
