#!/usr/bin/env python3
"""Mockers reel from the owner's 3 Placeit mockup videos (4 Dec 2026), styled on the owner's Pinterest refs:
  Made By Society = 1/6 s photo-flip, inset frame over blurred bg;  WANF = quick varied cuts (wide, print
  close-up, extreme close-up) then a hero hold with space for text; film grade + grain; MOCKERS typing end card.
  Only front-facing frames are used (back views show no print).  Print position is found per frame from the ink
  (black ink on white hoodie, yellow ink on the Beetroot Purple sweatshirt) and smoothed, so punch-ins stay centred.
  python3 mockup_reel_render.py <dir with sweat.mp4 hood.mp4 hanger.mp4> <out.mp4> [--text]"""
import subprocess, sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1], sys.argv[2]; TEXT = '--text' in sys.argv
W, H, FPS = 1080, 1920, 24
FONTS = os.path.join(SRC, '..', 'vase', 'fonts', 'fontsource-montserrat', 'files')

def frames(name):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(SRC, name + '.mp4'), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                       capture_output=True, check=True).stdout
    w, h = (1080, 1920) if name == 'hanger' else (1080, 1080)
    return np.frombuffer(p, np.uint8).reshape(-1, h, w, 3)
V = {n: frames(n) for n in ('sweat', 'hood', 'hanger')}
FRONT = {'sweat': (0, 118), 'hood': (0, 118), 'hanger': (0, 160)}

def ink_track(n):
    a, (f0, f1) = V[n], FRONT[n]; out = []
    for i in range(len(a)):
        if not f0 <= i <= f1: out.append(None); continue
        im = a[i, ::2, ::2].astype(int); r, g, b = im[..., 0], im[..., 1], im[..., 2]
        m = (r > 170) & (g > 120) & (b < 110) & (r - b > 90) if n == 'sweat' else (r + g + b < 200)
        h, w = m.shape; m[: int(h * .12)] = 0; m[int(h * .75):] = 0; m[:, : int(w * .15)] = 0; m[:, int(w * .85):] = 0
        if m.sum() < 40: out.append(None); continue
        def span(prof, k=9):                                   # contiguous dense run around the peak (ignores stray shadows)
            prof = np.convolve(prof, np.ones(k) / k, 'same'); pk = int(prof.argmax()); thr = prof[pk] * .06
            a = pk
            while a > 0 and prof[a - 1] > thr: a -= 1
            b = pk
            while b < len(prof) - 1 and prof[b + 1] > thr: b += 1
            return a * 2, b * 2
        y0, y1 = span(m.sum(1)); m2 = m.copy(); m2[: y0 // 2] = 0; m2[y1 // 2 + 1:] = 0; x0, x1 = span(m2.sum(0), 41)
        out.append(((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0))
    good = [i for i, t in enumerate(out) if t]; arr = np.array([out[i] for i in good])
    seg = np.zeros(len(arr), int)                                 # don't smooth across a hard cut (scale jump)
    for j in range(1, len(arr)): seg[j] = seg[j - 1] + (abs(arr[j, 2] / arr[j - 1, 2] - 1) > .25 or abs(arr[j, 1] - arr[j - 1, 1]) > 120)
    k = 9; sm = np.array([arr[max(0, j - k): j + k + 1][seg[max(0, j - k): j + k + 1] == seg[j]].mean(0) for j in range(len(arr))])
    res = [None] * len(out)
    for j, i in enumerate(good): res[i] = tuple(sm[j])
    return res
TRK = {n: ink_track(n) for n in V}
for n in V: print(n, 'tracked', sum(t is not None for t in TRK[n]), [tuple(int(v) for v in TRK[n][i]) for i in (10, 60, 90, 120) if TRK[n][i]])

def fit(img, cx, cy, cw, ch, ow, oh):
    sw, sh = img.shape[1], img.shape[0]
    cw = min(cw, sw); ch = min(ch, sh)
    x0 = int(np.clip(cx - cw / 2, 0, sw - cw)); y0 = int(np.clip(cy - ch / 2, 0, sh - ch))
    p = Image.fromarray(img[y0: y0 + int(ch), x0: x0 + int(cw)])
    p = p.resize((ow, oh), Image.LANCZOS)
    if cw < ow * .8: p = p.filter(ImageFilter.UnsharpMask(2, 60, 2))
    return p

def shot_full(n, i, zoom, t=0.0):
    """full-bleed 9:16. zoom = print width as fraction of frame width (None = widest)."""
    img = V[n][i]; cx, cy, pw = TRK[n][i]; sw, sh = img.shape[1], img.shape[0]
    if zoom is None: ch = sh; cw = ch * W / H
    else: cw = pw / zoom; ch = cw * H / W
    if ch > sh: ch = sh; cw = ch * W / H
    cw *= 1 - .04 * t; ch *= 1 - .04 * t                       # slow push within the shot
    ycen = cy + (ch * .06 if zoom and zoom > .5 else 0)
    return fit(img, cx, ycen if zoom else sh / 2 if n == 'hanger' else cy + ch * .18, cw, ch, W, H)

def shot_inset(n, i, zoom):
    """Made By Society: blurred, darkened cover of the frame + an inset at 82% width."""
    img = V[n][i]; cx, cy, pw = TRK[n][i]; sw, sh = img.shape[1], img.shape[0]
    bg = fit(img, sw / 2, sh / 2, sh * W / H if sw / sh < W / H else sh * W / H, sh, W // 8, H // 8)
    bg = bg.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR)
    bg = Image.blend(bg, Image.new('RGB', (W, H), (20, 20, 20)), .35)
    iw = int(W * .82); ih = int(iw * 5 / 4)
    cw = min(sw, pw / zoom if zoom else sw); ch = cw * ih / iw
    if ch > sh: ch = sh; cw = ch * iw / ih
    ins = fit(img, cx, cy + ch * .15, cw, ch, iw, ih)
    bg.paste(ins, ((W - iw) // 2, int(H * .17)))
    return bg

# ---------- edit list ----------
EDL = []
# 1) 2 s photo-flip, 4 frames each (MBS)
flip = [('hanger', 10, None), ('sweat', 15, .55), ('hood', 20, .5), ('hanger', 100, .6), ('sweat', 60, None),
        ('hood', 70, .75), ('hanger', 130, .45), ('sweat', 100, .8), ('hood', 105, None), ('hanger', 40, .3),
        ('sweat', 35, .6), ('hood', 45, .62)]
for n, i, z in flip: EDL += [('inset', n, i + k, z, 0) for k in range(4)]
# 2) WANF-style cuts, 8-12 frames each, full bleed: wide / print / extreme print
cuts = [('hood', 5, None, 10), ('hood', 30, .74, 8), ('sweat', 0, None, 10), ('sweat', 45, .82, 10),
        ('hanger', 90, .55, 10), ('hanger', 120, .78, 12), ('hood', 85, .62, 10), ('sweat', 80, .5, 12)]
for n, i, z, L in cuts: EDL += [('full', n, i + k, z, k / L) for k in range(L)]
# 3) hero hold on the hanger wide shot (space around for text), 3 s
EDL += [('full', 'hanger', 6 + k, None, k / 72 * .5) for k in range(72)]
# 4) end card 2.2 s
EDL += [('card', None, k, None, 0) for k in range(53)]

font = ImageFont.truetype(os.path.join(FONTS, 'montserrat-latin-700-normal.woff'), 64)
small = ImageFont.truetype(os.path.join(FONTS, 'montserrat-latin-500-normal.woff'), 28)
tfont = ImageFont.truetype(os.path.join(FONTS, 'montserrat-latin-800-normal.woff'), 46)
def card(k):
    im = Image.new('RGB', (W, H), (8, 8, 8)); d = ImageDraw.Draw(im); word = 'MOCKERS'
    n = min(len(word), k // 3); tw = sum(d.textlength(c, font=font) for c in word) + 24 * 6; x = (W - tw) / 2
    for c in word[:n]: d.text((x, H / 2), c, font=font, fill='white', anchor='lm'); x += d.textlength(c, font=font) + 24
    if n < len(word) and (k // 6) % 2 == 0: d.rectangle([x, H / 2 - 34, x + 5, H / 2 + 34], fill='white')
    if k > 26: d.text((W / 2, H / 2 + 78), 'm o c k e r s . s h o p', font=small, fill=(190, 190, 190), anchor='mm')
    return im

yy, xx = np.mgrid[0:H, 0:W]; VIG = 1 - .28 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 2
VIG = VIG[..., None].astype(np.float32); rng = np.random.default_rng(7)
def grade(im, strength=1.0):
    a = np.asarray(im, np.float32) / 255
    a = a ** np.array([0.97, 1.0, 1.05], np.float32)            # warm
    a = .5 + (a - .5) * 1.06                                     # contrast
    a = a * (1 - .5 * strength + .5 * strength * VIG) if strength else a
    g = rng.normal(0, .028, (H // 2, W // 2, 1)).astype(np.float32).repeat(2, 0).repeat(2, 1)
    a = a + g * strength
    return (np.clip(a, 0, 1) * 255).astype(np.uint8)

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
hero0 = len(EDL) - 72 - 53
for j, (kind, n, i, z, t) in enumerate(EDL):
    if kind == 'card': im = card(i); s = .4
    else:
        im = shot_inset(n, i, z) if kind == 'inset' else shot_full(n, i, z, t); s = 1
        if kind == 'full' and n == 'hanger' and z is None and TEXT and j >= hero0 + 10:
            d = ImageDraw.Draw(im); a = min(255, (j - hero0 - 10) * 20)
            d.text((60, 300), 'SAME SHIT', font=tfont, fill=(20, 20, 20, a), anchor='lm')
            d.text((W - 60, 300), 'DIFFERENT YEAR', font=tfont, fill=(20, 20, 20, a), anchor='rm')
    enc.stdin.write(grade(im, s).tobytes())
enc.stdin.close(); enc.wait(); print(OUT, len(EDL) / FPS, 's')
