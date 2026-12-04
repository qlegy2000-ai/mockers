#!/usr/bin/env python3
"""'Colour variety' reel (owner ref 4 Dec 2026: editorial white page, model on the left, product detail on the right,
colour dots with the active one bigger, words fading in, colours pushing in from the right, faster cuts at the end).
Built only from our own live product photos (white background), one design across all its colours.
  python3 colour_reel_render.py <img dir with H_<Colour>.jpg> <fonts dir> <out.mp4>"""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
IMG, FONTS, OUT = sys.argv[1:4]
W, H, FPS = 1080, 1920, 30
BG = 255
ORDER = ['Black', 'AegeanBlue', 'Offwhite', 'Purple', 'IronGrey']
LABEL = {'Black': 'black', 'AegeanBlue': 'aegean blue', 'Offwhite': 'off-white', 'Purple': 'purple', 'IronGrey': 'iron grey'}
F = lambda w, s: ImageFont.truetype(os.path.join(FONTS, f'montserrat-latin-{w}-normal.woff'), s)

MS = 1.1                                                  # model scale
CARD = 250; RX = 805                                      # right column
looks = {}
for c in ORDER:
    im = Image.open(os.path.join(IMG, f'H_{c}.jpg')).convert('RGB'); a = np.asarray(im).astype(int)
    m = a.min(2) < 235; xs = np.nonzero(m.any(0))[0]; cx = (xs.min() + xs.max()) / 2
    # garment colour: median of the lower body (below the print, away from hands)
    gx0, gx1 = int(cx - 120), int(cx + 120); g = a[740:820, gx0:gx1].reshape(-1, 3); col = tuple(int(v) for v in np.median(g, 0))
    # print: pixels in the chest box that differ strongly from the garment colour
    d = np.abs(a - np.array(col)).sum(2) > 140; d[:, :int(cx - 260)] = 0; d[:, int(cx + 260):] = 0; d[:460] = 0; d[600:] = 0
    ys, xs2 = np.nonzero(d)                    # print band only (face/neck sit above y 460, hands/pocket below 600)
    px = (np.percentile(xs2, 2) + np.percentile(xs2, 98)) / 2; py = (np.percentile(ys, 2) + np.percentile(ys, 98)) / 2
    pw = np.percentile(xs2, 98) - np.percentile(xs2, 2)
    if pw > 210: px = np.median(xs2); pw = 185          # a drawstring/hand caught in the band: fall back to the typical print width
    s = int(pw * 1.55); card = im.crop((int(px - s / 2), int(py - s / 2), int(px + s / 2), int(py + s / 2))).resize((CARD, CARD), Image.LANCZOS)
    card = card.filter(ImageFilter.UnsharpMask(1.5, 50, 2))
    mw, mh = int(im.width * MS), int(im.height * MS); model = im.resize((mw, mh), Image.LANCZOS)
    looks[c] = dict(model=np.asarray(model), cx=cx * MS, card=np.asarray(card), col=col)
    print(c, 'garment', col, 'print at', int(px), int(py), 'w', int(pw))

def page(c, dx=0, alpha=1.0, base=None):
    """composite one look onto the page (darken blend: our photos are pure white, so white = transparent)"""
    L = looks[c]; out = base if base is not None else np.full((H, W, 3), BG, np.uint8)
    m = L['model']; mh, mw = m.shape[:2]; x0 = int(370 - L['cx'] + dx); y0 = H - mh
    if alpha < 1: m = (255 - (255 - m.astype(np.float32)) * alpha).astype(np.uint8)
    xa, xb = max(0, x0), min(W, x0 + mw)
    if xb > xa: out[y0:, xa:xb] = np.minimum(out[y0:, xa:xb], m[:, xa - x0: xb - x0])
    cd = L['card']; cx0 = int(RX + dx * 1.25); cy0 = 790
    if alpha < 1: cd = (255 - (255 - cd.astype(np.float32)) * alpha).astype(np.uint8)
    xa, xb = max(0, cx0), min(W, cx0 + CARD)
    if xb > xa: out[cy0:cy0 + CARD, xa:xb] = cd[:, xa - cx0: xb - cx0]
    return out

# ---------- timeline ----------
seq = []                                    # (colour, frames, push)
for c in ORDER: seq.append((c, 42, True))   # 5 x 1.4 s with a push-in
for c in ORDER[1:] + ORDER[:1]: seq.append((c, 9, False))   # quick flip, 0.3 s each
seq.append(('Black', 66, False))             # end hold
T = sum(n for _, n, _ in seq)
# text: (start frame, end frame, [(word, font, line)]) words fade in one by one
light, bold, small, smb = F(300, 96), F(700, 96), F(500, 32), F(700, 34)
HEAD1 = [('same', light, 0), ('shit,', light, 0), ('different', light, 1), ('year.', bold, 2)]
HEAD2 = [('the', light, 0), ('oversized', bold, 0), ('hoodie,', bold, 1), ('in 5 colours,', light, 2), ('obviously.', bold, 3)]
SUB1 = ['five colours.', 'zero resolutions.']
def ease(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3

def draw_text(im, f):
    d = ImageDraw.Draw(im)
    def words(ws, t0, y0, step=7):
        x = {}; 
        for k, (w, fn, ln) in enumerate(ws):
            t = (f - t0 - k * step) / 8
            if t <= 0: continue
            e = ease(t); x.setdefault(ln, 72); col = int(17 + (200 - 17) * (1 - e))
            d.text((x[ln], y0 + ln * 110 + (1 - e) * 18), w, font=fn, fill=(col, col, col), anchor='ls')
            x[ln] += d.textlength(w + ' ', font=fn)
    if f < 200:                              # phase 1
        words(HEAD1, 8, 360)
        for k, s in enumerate(SUB1):
            t = (f - 60 - k * 14) / 8
            if t > 0: e = ease(t); col = int(30 + 170 * (1 - e)); d.text((RX, 1210 + k * 44), s, font=small, fill=(col, col, col))
    else:                                    # phase 2
        words(HEAD2, 200, 330, 6)
    # bottom right: price line + url at the end
    if f > T - 60:
        e = ease((f - (T - 60)) / 10); col = int(17 + 200 * (1 - e))
        d.text((RX, 1220), 'mockers.shop', font=smb, fill=(col, col, col))

def dots(im, c, f_in):
    d = ImageDraw.Draw(im); x = RX + 18; y = 1150
    for k in ORDER:
        r = 13
        if k == c: r = 13 + 8 * ease(f_in / 6)
        col = looks[k]['col']
        d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(200, 200, 200) if sum(col) > 600 else None, width=2)
        x += 52
    d.text((RX, 1100), LABEL[c], font=small, fill=(110, 110, 110), anchor='ls')

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
f = 0; prev = None; PUSH = 10
for c, n, push in seq:
    for k in range(n):
        if push and k < PUSH:
            e = ease(k / PUSH); base = None
            if prev: base = page(prev, dx=-520 * e, alpha=1 - e)
            arr = page(c, dx=520 * (1 - e), alpha=e, base=base)
        else: arr = page(c)
        im = Image.fromarray(arr); dots(im, c, k); draw_text(im, f)
        enc.stdin.write(np.asarray(im).tobytes()); f += 1
    prev = c
enc.stdin.close(); enc.wait(); print(OUT, f / FPS, 's')
