"""Cinematic grade: S-curve contrast, teal shadows / warm highlights, soft bloom, vignette, fine grain.
python3 grade.py <in> <out> [strength 0-1]"""
import sys, numpy as np
from PIL import Image
import scipy.ndimage as nd
a = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float) / 255
k = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
L = a @ [0.299, 0.587, 0.114]
# S-curve on luma, keep colour ratios
Lc = np.clip(L, 1e-4, 1); s = 1 / (1 + np.exp(-(Lc - 0.5) * 6)); s = (s - s.min()) / (s.max() - s.min())
Ln = Lc * (1 - 0.55 * k) + s * 0.55 * k
b = a * (Ln / Lc)[..., None]
# split tone: shadows teal, highlights warm
sh = np.clip(1 - Ln * 2, 0, 1)[..., None]; hi = np.clip(Ln * 2 - 1, 0, 1)[..., None]
b = b + k * (sh * np.array([-0.035, 0.012, 0.03]) + hi * np.array([0.035, 0.012, -0.03]))
# gentle desaturation of mids for a filmic palette
g = (b @ [0.299, 0.587, 0.114])[..., None]; b = g + (b - g) * (1 - 0.12 * k)
# bloom on highlights
hl = np.clip((b - 0.75) / 0.25, 0, 1); bl = nd.gaussian_filter(hl, (18, 18, 0)); b = b + bl * 0.12 * k
# vignette + grain
H, W = L.shape; yy, xx = np.mgrid[:H, :W]
v = 1 - 0.32 * k * (((xx / W - .5) ** 2 + (yy / H - .45) ** 2) / .5) ** 1.2
b = b * v[..., None] + np.random.default_rng(7).normal(0, float(__import__("os").environ.get("GRAIN","0.012")), (H, W, 1))
Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)).save(sys.argv[2], quality=94)
