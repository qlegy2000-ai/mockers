#!/usr/bin/env python3
"""Big centred BACK print mockups (owner 4 Dec, e.g. MUSIC BY FORCE on sweatshirts + oversized tees).
Back-view WHITE blanks are recoloured with recolor_blank.recolor (folds kept), the back panel is measured from
the garment mask (collar = top of the garment at the centre column, width = garment width at the shoulder-blade
line), and the exact Canva artwork is placed centred, width = W x back width, top = collar + 0.14 x back width,
with print_realism.place().
  python3 back_print_mockups.py <blanks.json> <design-id> <light art|none> <dark art> <W> <out dir>
blanks.json: {"Sweatshirt": [["path/white.png", "M", optional [collar_y, back_w, centre_x] or null, optional "sym" | cut-out png]], "heavy": [[..., "M"], [..., "F"]], "light": [...]}"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from recolor_blank import lin, srgb, cotton
from garment_mask import garment_mask, cutout_mask, symmetrize
from print_realism import place
BL, D, LIGHT_ART, DARK_ART, W, OUT = sys.argv[1:7]; W = float(W)
os.makedirs(OUT, exist_ok=True); os.makedirs(f'{OUT}/blank', exist_ok=True)
HEX = {"Sweatshirt": {"Black": "#262626", "Offwhite": "#ece4d2", "BeetrootPurple": "#3a0b1a", "DarkGreen": "#1d3322", "DarkBlue": "#0e1b33"},
       "heavy": {"White": None, "Black": "#262626", "DarkGreen": "#34493a", "Burgundy": "#4f2a34", "BeetrootPurple": "#33101f"},
       "light": {"White": None, "Black": "#262626", "Burgundy": "#4f2a34", "Pink": "#ffb6c1", "AegeanBlue": "#0c4157"}}
LIGHT = {"Offwhite", "White", "Pink"}
blanks = json.load(open(BL))

def measure(m):
    H, Wd = m.shape; ys, xs = np.nonzero(m)
    cx0 = int(np.median(xs)); col = m[:, cx0 - 15:cx0 + 15].any(1); neck = int(np.argmax(col))
    ws = []
    for y in range(neck + int(.16 * H), neck + int(.22 * H), 4):
        r = np.where(m[y])[0]
        if len(r): ws.append((r.max() - r.min(), r.min(), r.max()))
    w, x0, x1 = sorted(ws)[len(ws) // 2]
    return neck, w, (x0 + x1) / 2

def art(p):
    a = Image.open(p).convert('RGBA'); return a.crop(a.split()[-1].point(lambda v: 255 if v > 20 else 0).getbbox())

MASKS = {}
from scipy import ndimage as ndi
res = []
for line, items in blanks.items():
    for c, hx in HEX[line].items():
        ap = LIGHT_ART if c in LIGHT else DARK_ART
        if ap == 'none': res.append((line, c, None, 'skip dark-garment design')); continue
        outs = []
        for it in items:
            src, g = it[0], it[1]
            a0 = np.array(Image.open(src).convert('RGB')); H, Wd = a0.shape[:2]
            key = (src, 'm')
            if key not in MASKS:   # optional 4th item: background-removed cut-out of the same photo (cleaner mask)
                if len(it) > 3 and it[3] == 'sym': MASKS[key] = symmetrize(garment_mask(a0), a0)   # mirror-fill sleeve gaps
                elif len(it) > 3: MASKS[key] = cutout_mask(np.array(Image.open(it[3]).convert('RGBA').resize((Wd, H))))
                else: MASKS[key] = garment_mask(a0)
            m = MASKS[key]; mm = ndi.gaussian_filter(m.astype(float), 1.2)[..., None]
            b = f'{OUT}/blank/{line}_{g}_{c}.png'
            if hx:   # same linear-light shading transfer as recolor_blank.recolor, on the GrabCut mask
                Y = (lin(a0.astype(float)) * [0.2126, 0.7152, 0.0722]).sum(-1); ref = np.percentile(Y[m], 85)
                tgt = lin(np.array([int(hx[i:i + 2], 16) for i in (1, 3, 5)], float))
                new = cotton(srgb(tgt * np.clip(Y / ref, 0, 1.25)[..., None]), 0.03)
            else: new = cotton(a0.astype(float), 0.012)
            Image.fromarray(np.clip(mm * new + (1 - mm) * a0, 0, 255).astype(np.uint8)).save(b)
            neck, bw, cx = it[2] if len(it) > 2 and it[2] else measure(m)   # manual landmarks for awkward poses
            A = art(ap); pw = W * bw; ph = A.height * pw / A.width; A = A.resize((round(pw), round(ph)), Image.LANCZOS)
            o = f'{OUT}/{D}_{line}_{c}_{g}_back.jpg'
            place(Image.open(b).convert('RGB'), A, round(cx - pw / 2), round(neck + 0.14 * bw), tone=0.98, mute=0.03, shade=1.1, weave=0.5).save(o, quality=93)
            outs.append(o)
        res.append((line, c, outs, 'ok'))
json.dump(res, open(f'{OUT}/{D}_back.json', 'w'), indent=0)
for r in res: print(r[0], r[1], r[3], len(r[2] or []))
