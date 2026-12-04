#!/usr/bin/env python3
"""Mockups for one new design on every garment line (hoodie, sweatshirt, Heavy / Light-Soft / Regular Fit tees),
with the current house rules (Dec 2026):
  - exact Canva artwork (transparent PNG), light-ink version on light garments, dark-garment version on darks
  - hoodie/sweatshirt: models_clean blanks (sw Offwhite from models/), centre = neckline centre
    (catalog-build/hoodie_sweat_neck_centres.json), top 0.20 x chest below the neckline
  - tees: top 0.30 x chest (owner 2 Dec); Heavy + Light-Soft on the 10 generated models (hp/col),
    Regular Fit male = new front-facing model (rfgen M1), female = RegularFitF
  - print_realism.place() on everything; contrast check (lowcontrast) skips colours where the ink disappears
  python3 new_design_mockups.py <scratch dir> <design-id> <light art.png|none> <dark art.png> <width x chest> <out dir> [male female]
  env LINES=Hoodie,regular limits the garment lines; light art 'none' = dark garments only"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from compose_v2 import LANDMARKS, FILES
from print_realism import place
from measure_placement import _lab
SC, D, LIGHT_ART, DARK_ART, W, OUT = sys.argv[1:7]; W = float(W)
MALE, FEMALE = (sys.argv[7:9] if len(sys.argv) > 8 else ('M3', 'F3'))
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
NC = json.load(open(os.path.join(HERE, 'catalog-build/hoodie_sweat_neck_centres.json')))
GC = {"Black": "#121212", "Offwhite": "#fffef4", "Purple": "#3a2440", "IronGrey": "#2b2b2b", "AegeanBlue": "#0d3241",
      "DarkGreen": "#152A18", "DarkBlue": "#011124", "BeetrootPurple": "#2E0512", "White": "#f2f2f2", "Burgundy": "#47262f",
      "Pink": "#ffb6c1"}
LIGHT = {"Offwhite", "White", "Pink"}
LINES = {"Hoodie": ["Black", "Offwhite", "Purple", "IronGrey", "AegeanBlue"],
         "Sweatshirt": ["Black", "Offwhite", "BeetrootPurple", "DarkGreen", "DarkBlue"],
         "heavy": ["White", "Black", "DarkGreen", "Burgundy", "BeetrootPurple"],
         "light": ["White", "Black", "Burgundy", "Pink", "AegeanBlue"],
         "regular": ["White", "Black", "AegeanBlue", "Burgundy"]}

def art_img(p):
    a = Image.open(p).convert('RGBA'); return a.crop(a.split()[-1].point(lambda v: 255 if v > 20 else 0).getbbox())
def lowcontrast(p, col):
    a = np.asarray(Image.open(p).convert('RGBA')).astype(float); m = a[..., 3] > 200
    L = _lab(a[..., :3][m])[:, 0]; g = _lab(np.array([[[int(GC[col][i:i + 2], 16) for i in (1, 3, 5)]]], float))[0, 0, 0]
    return float((np.abs(L - g) < (22 if col in LIGHT else 25)).mean())
def rgb(p):
    im = Image.open(p)
    if im.mode == 'RGBA': b = Image.new('RGB', im.size, 'white'); b.paste(im, mask=im.split()[-1]); return b
    return im.convert('RGB')
def put(base, ap, neck, cw, cx, top, out, k=1.0):
    a = art_img(ap); pw = W * k * cw; ph = a.height * pw / a.width; a = a.resize((round(pw), round(ph)), Image.LANCZOS)
    place(base, a, round(cx - pw / 2), round(neck + top * cw), tone=0.98, mute=0.03, shade=1.1, weave=0.5).save(out, quality=93)
    return out

res = []
ONLY = os.environ.get('LINES', '').split(',') if os.environ.get('LINES') else list(LINES)
for line, cols in LINES.items():
    if line not in ONLY: continue
    for c in cols:
        ap = LIGHT_ART if c in LIGHT else DARK_ART
        if ap == 'none': res.append((line, c, None, 'skip: dark-garment design')); continue
        lc = lowcontrast(ap, c)
        if lc > 0.35: res.append((line, c, None, f'skip low contrast {lc:.0%}')); continue
        if line in ('Hoodie', 'Sweatshirt'):
            neck, cw, _ = LANDMARKS[(line, c)]
            src = f'{SC}/models/{FILES[line].format(c)}' if (line, c) == ('Sweatshirt', 'Offwhite') else f'{SC}/models_clean/{FILES[line].format(c)}'
            o = put(rgb(src), ap, neck, cw, NC[f'{line}|{c}'], 0.20, f'{OUT}/{D}_{line}_{c}.jpg'); res.append((line, c, [o], 'ok'))
        else:
            outs = []
            for g in ('M', 'F'):
                o = f'{OUT}/{D}_{line}_{c}_{g}.jpg'
                if line == 'regular' and g == 'M':
                    neck, cw, cx = json.load(open(f'{SC}/rfgen/landmarks.json'))['M1']; base = rgb(f'{SC}/rfgen/col/M1_{c}.png')
                elif line == 'regular':
                    neck, cw, cx = LANDMARKS[('RegularFitF', c)]; base = rgb(f'{SC}/rfm/rff_{c}.png'); k = 1.25  # landmark chest is narrow on this model
                if line != 'regular' or g == 'M': k = 1.0
                if line != 'regular':
                    m = MALE if g == 'M' else FEMALE
                    neck, cw, cx = json.load(open(f'{SC}/hp/landmarks.json'))[m]; base = rgb(f'{SC}/hp/col/{m}_{c}.png')
                outs.append(put(base, ap, neck, cw, cx, 0.30, o, k))
            res.append((line, c, outs, 'ok'))
json.dump(res, open(f'{OUT}/{D}_mockups.json', 'w'), indent=0)
for r in res: print(r[0], r[1], r[3], len(r[2] or []))
