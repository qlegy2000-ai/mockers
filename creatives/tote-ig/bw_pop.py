"""Cool black-and-white photo, only the print keeps its colour.
python3 bw_pop.py <base.png> <composite.jpg> <out.jpg>"""
import sys, numpy as np
from PIL import Image
import scipy.ndimage as nd
b = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
c = np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(float)
# ink alpha = how far the composite moved from the base (print pixels only)
d = np.abs(c - b).max(-1)
a = np.clip((d - 12) / 60, 0, 1); a = nd.gaussian_filter(a, 0.8)[..., None]
L = (c * [0.299, 0.587, 0.114]).sum(-1)
L = 255 * np.clip((L / 255 - 0.5) * 1.18 + 0.48, 0, 1) ** 1.05   # punchier contrast, deeper blacks
g = np.stack([L * 0.96, L * 0.99, L * 1.04], -1)                  # cool steel tint
yy, xx = np.mgrid[:L.shape[0], :L.shape[1]]
v = 1 - 0.28 * (((xx / L.shape[1] - .5) ** 2 + (yy / L.shape[0] - .5) ** 2) / .5)  # vignette
g = g * v[..., None] + np.random.default_rng(1).normal(0, 4, L.shape)[..., None]   # film grain
out = g * (1 - a) + c * a
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(sys.argv[3], quality=94)
