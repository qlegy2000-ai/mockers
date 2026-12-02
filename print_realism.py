"""Realistic print compositing for garment mockups (owner 2 Dec: flat prints look fake).

place(base, art, x, y) puts a resized RGBA artwork onto an RGB(A) garment photo so that it
  1. follows the folds: pixels are displaced along the garment's luminance gradient,
  2. takes the garment's light and shadow: ink is multiplied by the local shading,
  3. shows the fabric weave: high-frequency garment texture is added back on top of the ink,
  4. sits in the cotton: edges softened slightly, ink opacity just under 100%.
"""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

def _lum(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]

def place(base, art, x, y, displace=1.5, shade=1.35, weave=0.8, opacity=0.93, soften=0.8, tone=0.93, mute=0.10, grain=2.2):
    base = base.convert("RGB"); B = np.asarray(base).astype(np.float32)
    A = np.asarray(art.convert("RGBA")).astype(np.float32)
    h, w = A.shape[:2]; H, W = B.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return base
    pad = 40
    px0, py0, px1, py1 = max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad)
    region = B[py0:py1, px0:px1]; L = _lum(region)
    # art on a canvas the size of the padded region
    canvas = np.zeros(region.shape[:2] + (4,), np.float32)
    ax0, ay0 = x0 - x, y0 - y
    canvas[y0 - py0:y1 - py0, x0 - px0:x1 - px0] = A[ay0:ay0 + (y1 - y0), ax0:ax0 + (x1 - x0)]
    # 1. displacement along folds (smooth luminance gradient)
    Ls = ndi.gaussian_filter(L, 6)
    Lf = ndi.gaussian_filter(L, 18)                      # only broad folds bend the print, never fabric noise
    gy, gx = np.gradient(Lf)
    dx = np.clip(gx * displace, -3, 3); dy = np.clip(gy * displace, -3, 3)
    yy, xx = np.mgrid[0:L.shape[0], 0:L.shape[1]].astype(np.float32)
    warped = np.stack([ndi.map_coordinates(canvas[..., c], [yy - dy, xx - dx], order=1, mode="constant") for c in range(4)], -1)
    # 4a. soften edges slightly (ink bleed)
    if soften:
        warped[..., 3] = ndi.gaussian_filter(warped[..., 3], soften)
        for c in range(3): warped[..., c] = ndi.gaussian_filter(warped[..., c], soften * 0.6)
    alpha = np.clip(warped[..., 3] / 255.0 * opacity, 0, 1)[..., None]
    ink = warped[..., :3]
    # 2. shading: ratio of local luminance to the broad average of the print area
    ref = np.median(Ls[alpha[..., 0] > 0.5]) if (alpha > 0.5).any() else Ls.mean()
    sh = np.clip(Ls / max(ref, 1.0), 0.55, 1.35) ** shade
    ink = ink * sh[..., None]
    # 3. weave: high-frequency garment detail added to the ink
    hf = (L - ndi.gaussian_filter(L, 2.0))[..., None]
    ink = ink + hf * weave
    # 5. match the photo: ink never brighter than the scene allows, slightly muted, same film grain
    ink = ink * tone
    g = ink.mean(-1, keepdims=True); ink = g + (ink - g) * (1 - mute)
    rng = np.random.default_rng(7); ink = ink + rng.normal(0, grain, ink.shape[:2])[..., None]
    out = region * (1 - alpha) + np.clip(ink, 0, 255) * alpha
    B[py0:py1, px0:px1] = out
    return Image.fromarray(np.clip(B, 0, 255).astype(np.uint8))
