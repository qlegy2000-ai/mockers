#!/usr/bin/env python3
"""Make a blank model's garment colour solid and clean (owner feedback 29 Nov: no blotches/spots).
Garment pixels keep their fold shading (large-scale lightness) but lose mottling and colour
patches: chroma is set to the garment's median colour, fine/mid lightness noise is damped.
  python3 clean_garment.py in.png out.png"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from skimage import color

def clean(inp, out, damp_mid=0.45, damp_fine=0.35):
    im = Image.open(inp).convert("RGBA"); a = np.array(im).astype(float)
    lab = color.rgb2lab(a[..., :3] / 255)
    H, W = lab.shape[:2]
    # seed colour: median of the chest area (centre of image)
    c = lab[int(H*.45):int(H*.6), int(W*.4):int(W*.6)].reshape(-1, 3); ref = np.median(c, 0)
    d = np.sqrt(((lab[..., 1:] - ref[1:]) ** 2).sum(-1)) + 0.25 * np.abs(lab[..., 0] - ref[0])
    m = (d < 9 + 0.1 * ref[0]) & (a[..., 3] > 200)
    m = ndi.binary_opening(m, iterations=2)
    lbl, n = ndi.label(m); m = lbl == (np.bincount(lbl.ravel())[1:].argmax() + 1)
    m = ndi.binary_closing(m, iterations=3) & (a[..., 3] > 200)
    soft = ndi.gaussian_filter(m.astype(float), 1.5)
    L = lab[..., 0]
    def blur(x, s):  # mask-normalised blur so edges don't pull in skin/background
        return ndi.gaussian_filter(np.where(m, x, 0), s) / np.maximum(ndi.gaussian_filter(m.astype(float), s), 1e-3)
    big, mid = blur(L, 18), blur(L, 3)
    Ln = big + damp_mid * (mid - big) + damp_fine * (L - mid)
    ab = np.stack([np.full((H, W), ref[1]), np.full((H, W), ref[2])], -1)
    new = np.dstack([Ln, ab])
    rgb = np.clip(color.lab2rgb(new) * 255, 0, 255)
    a[..., :3] = soft[..., None] * rgb + (1 - soft[..., None]) * a[..., :3]
    Image.fromarray(a.astype(np.uint8), "RGBA").save(out)
    return m.mean()

if __name__ == "__main__":
    print(clean(sys.argv[1], sys.argv[2]))
