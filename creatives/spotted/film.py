# film.py in out.jpg : editorial finish (no caption bar): 1080x1350, soft film grain, slight vignette
import sys, numpy as np
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1]).convert('RGB').resize((1080,1350), Image.LANCZOS)
a = np.asarray(im).astype(np.float32)
rng = np.random.default_rng(7)
g = rng.normal(0, 1, (1350,1080)).astype(np.float32)
g = np.asarray(Image.fromarray(((g*40)+128).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32)-128
a += g[...,None]*0.18
yy, xx = np.mgrid[0:1350,0:1080]; r = np.hypot((xx-540)/540, (yy-675)/675)
a *= (1 - 0.10*np.clip(r-0.6, 0, 1))[...,None]
Image.fromarray(a.clip(0,255).astype(np.uint8)).save(sys.argv[2], quality=93)
