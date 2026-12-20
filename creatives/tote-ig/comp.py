"""Tote IG posts (owner 20 Dec): real artwork warped onto the blank tote in a Canva lifestyle photo.
Run from the scratchpad: python3 /home/user/mockers/creatives/tote-ig/comp.py <base.png> <design> <out.jpg> [ymin] [scale] [x0 x1] [ymax]"""
import sys; sys.path.insert(0, '/home/user/mockers'); sys.path.insert(0, '/home/user/mockers/creatives/tote')
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
import build

def coeffs(src, dst):
    # PIL perspective coeffs mapping output(dst) -> input(src)
    A = []; B = []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()

base, design, out = sys.argv[1], sys.argv[2], sys.argv[3]
ymin = int(sys.argv[4]) if len(sys.argv) > 4 else 0
k = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
im = Image.open(base).convert('RGB'); a = np.asarray(im).astype(float); H, W = a.shape[:2]
L = a.mean(-1)
m = L < 42; m[:ymin] = False
if len(sys.argv) > 7: x0, x1 = int(sys.argv[6]), int(sys.argv[7]); m[:, :x0] = False; m[:, x1:] = False
if len(sys.argv) > 8: m[int(sys.argv[8]):] = False
m = nd.binary_opening(m, iterations=6); lab, n = nd.label(m)
sz = nd.sum(m, lab, range(1, n + 1)); m = lab == (np.argmax(sz) + 1); m = nd.binary_fill_holes(m)
ys, xs = np.nonzero(m)
s, d = xs + ys, xs - ys
tl = (xs[s.argmin()], ys[s.argmin()]); br = (xs[s.argmax()], ys[s.argmax()])
tr = (xs[d.argmax()], ys[d.argmax()]); bl = (xs[d.argmin()], ys[d.argmin()])
print('corners', tl, tr, br, bl)
q = np.array([tl, tr, br, bl], float)
import os
if os.environ.get('CORNERS'): q = np.array(eval(os.environ['CORNERS']), float)  # [(x,y) tl, tr, br, bl]
from PIL import ImageDraw
pg = Image.new('L', (W, H), 0); ImageDraw.Draw(pg).polygon([tuple(map(float, p)) for p in q], fill=1)
clip = (np.asarray(pg) > 0) & (nd.gaussian_filter(L, 2) < 90)
# inset a little from the seams
c = q.mean(0); q = c + (q - c) * 0.94
art = build.art_for(design); aw, ah = art.size; asp = ah / aw
w = min(0.50, (0.10 / asp) ** 0.5, 0.42 / asp) * k
h = w * asp
# panel unit coords: art box centred at (0.5, 0.5)
SS = int(os.environ.get('SS', '1'))
U = 1000 * SS; cv = Image.new('RGBA', (U, U), (0, 0, 0, 0))
art = art.resize((int(w * U), int(h * U)), Image.LANCZOS)
cv.paste(art, ((U - art.width) // 2, (U - art.height) // 2), art)
src = [(0, 0), (U, 0), (U, U), (0, U)]
layer = cv.transform((W * SS, H * SS), Image.PERSPECTIVE, coeffs(src, [tuple(p * SS) for p in q]), Image.BICUBIC)
if SS > 1: layer = layer.resize((W, H), Image.LANCZOS)
la = np.asarray(layer).astype(float); ink, al = la[..., :3], la[..., 3:] / 255
# fabric shading: local luminance of the black canvas relative to its median
Lb = nd.gaussian_filter(L, 6); med = np.median(Lb[m]); shade = np.clip(Lb / max(med, 1), 0.55, 1.6)[..., None]
shade = shade ** 0.55
grain = (L - nd.gaussian_filter(L, 1.5))[..., None]
inkc = np.clip(ink * shade * 0.93 + grain * 1.6, 0, 255)
SOFT = float(__import__("os").environ.get("SOFT", "0.7")); ink = nd.gaussian_filter(ink, (SOFT, SOFT, 0)); al = nd.gaussian_filter(al[..., 0], SOFT) * nd.gaussian_filter(nd.binary_erosion(clip, iterations=3).astype(float), 1.0)
al = al[..., None] * 0.94
res = a * (1 - al) + inkc * al
Image.fromarray(res.astype(np.uint8)).save(out, quality=94)
