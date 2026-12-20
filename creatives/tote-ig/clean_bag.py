"""Smooth blotchy AI fabric on a black tote and add a fine even canvas weave.
python3 clean_bag.py <in.png> <out.png> "[(x,y)tl,tr,br,bl]" """
import sys, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
im = Image.open(sys.argv[1]).convert('RGB'); a = np.asarray(im).astype(float); H, W = a.shape[:2]
q = eval(sys.argv[3]); pg = Image.new('L', (W, H), 0); ImageDraw.Draw(pg).polygon(q, fill=255)
L = a.mean(-1); m = (np.asarray(pg) > 0) & (nd.gaussian_filter(L, 2) < 90)
m = nd.binary_erosion(m, iterations=4)
f = nd.gaussian_filter(m.astype(float), 3)[..., None]
low = nd.gaussian_filter(a, (14, 14, 0))           # keeps folds / light falloff
yy, xx = np.mgrid[:H, :W]; rng = np.random.default_rng(3)
weave = (np.sin(xx * 1.9) * np.sin(yy * 1.9)) * 0.9 + rng.normal(0, 0.9, (H, W))
weave = nd.gaussian_filter(weave, 0.6)[..., None]
clean = low + weave
Image.fromarray(np.clip(a * (1 - f) + clean * f, 0, 255).astype(np.uint8)).save(sys.argv[2])
