#!/usr/bin/env python3
"""Mockers beat reel (4 Dec 2026) from the owner's Canva photo mockups (L_HOODIES / L_SWEATSHIRTS MOCKUPS SQUARE).
Mood/rhythm taken from the owner's Pinterest refs (fast 1/6-s flips, beat-cut punch-ins, a held drop, clean type),
NOT a copy. Brand type: Fredoka, #FBCD06 (owner rule). Cut on a 120 BPM grid (beat = 12 frames at 24 fps) so any
120 BPM trending sound lines up when the owner adds music in Instagram/TikTok/Meta.
Only mockups whose design + colour are on sale on the live store (checked 4 Dec) are used.
  python3 mockers_beat_reel.py <hd dir> <sw dir> <fonts dir> <out.mp4>"""
import sys, os, subprocess, colorsys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HD, SW, FONTS, OUT = sys.argv[1:5]
W, H, FPS, BEAT = 1080, 1920, 24, 12
YEL = (251, 205, 6)
FB = lambda s, w=700: ImageFont.truetype(os.path.join(FONTS, f'fredoka-latin-{w}-normal.woff'), s)

HOOD = [1, 24, 25, 29, 30, 31, 33, 34, 39, 44, 48, 54, 57, 61, 63, 66, 71, 75, 85, 87, 89, 90, 96, 98, 106, 114, 115, 121, 139, 140, 141, 150, 152, 153, 161, 162, 186, 194, 225, 226]
SWEAT = [13, 14, 21, 22, 24, 26, 28, 29, 36, 37, 44, 45, 47, 48, 49, 52, 55, 56, 61, 63, 72, 77, 79, 81, 88, 90, 94, 103, 105, 109, 111, 112, 119, 161, 167, 170, 175, 176, 178, 182, 187]
cache = {}
def img(key):
    if key not in cache:
        d, n = key; cache[key] = Image.open(os.path.join(HD if d == 'h' else SW, f'{n:03d}.jpg')).convert('RGB').resize((1080, 1080))
    return cache[key]
def bg_hue(key):
    a = np.asarray(img(key).resize((54, 54))).astype(float) / 255
    edge = np.concatenate([a[:6, :6].reshape(-1, 3), a[:6, -6:].reshape(-1, 3)]).mean(0)
    h, l, s = colorsys.rgb_to_hls(*edge)
    return (h if s > .25 and .15 < l < .9 else 2 + l), edge

def cover(im, zoom=1.0, cy=.5, dx=0):
    """full-bleed 9:16 from a square: crop a vertical strip (chest-centred), scale up."""
    cw = 1080 / zoom * 9 / 16; ch = 1080 / zoom
    x0 = (1080 - cw) / 2 + dx; y0 = np.clip(cy * 1080 - ch / 2, 0, 1080 - ch)
    return im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))

def framed(im, zoom=1.0):
    """brand card: the square photo full-width on near-black, captions live in the black above/below (no upscale,
    no smeared backdrop). zoom pushes in inside the square."""
    if zoom != 1:
        s_ = 1080 / zoom; o = (1080 - s_) / 2; sq = im.resize((1080, 1080), Image.LANCZOS, box=(o, o, o + s_, o + s_))
    else: sq = im
    c = Image.new('RGB', (W, H), (12, 12, 12)); c.paste(sq, (0, 420)); return c

def caption(im, lines, t, y, size=92, step=3):
    """Fredoka #FBCD06 with a heavy black outline; words pop in every `step` frames with a little overshoot."""
    d = ImageDraw.Draw(im); f = FB(size); k = 0
    for li, line in enumerate(lines):
        words = line.split(' '); widths = [d.textlength(w, font=f) for w in words]; sp = size * .5
        x = (W - (sum(widths) + sp * (len(words) - 1))) / 2
        for w, wd in zip(words, widths):
            tt = t - k * step; k += 1
            if tt >= 0:
                sc = 1 + .25 * max(0, 1 - tt / 4) * (1 if tt < 4 else 0)
                fs = FB(int(size * sc)); yy = y + li * size * 1.08
                d.text((x + wd / 2, yy), w, font=fs, fill=YEL, anchor='mm', stroke_width=max(6, size // 11), stroke_fill=(0, 0, 0))
            x += wd + sp

def tag(im, text, t):
    if t < 6: return
    d = ImageDraw.Draw(im); d.text((W / 2, 1580), text, font=FB(44, 500), fill=(235, 235, 235), anchor='mm')

rng = np.random.default_rng(3)
def grade(im, grain=.022):
    a = np.asarray(im, np.float32) / 255
    a = .5 + (a - .5) * 1.05
    a += rng.normal(0, grain, (H // 2, W // 2, 1)).astype(np.float32).repeat(2, 0).repeat(2, 1)
    return (np.clip(a, 0, 1) * 255).astype(np.uint8)

def whip(a, b, k, n=4, right=True):
    """directional whip: a slides out, b slides in, both motion-blurred."""
    e = (k + 1) / n; off = int(W * e) * (1 if right else -1)
    c = Image.new('RGB', (W, H)); c.paste(a, (-off, 0)); c.paste(b, (W - off if right else -W - off, 0))
    return c.filter(ImageFilter.BoxBlur(0)).transform((W, H), Image.AFFINE, (1, 0, 0, 0, 1, 0)) if False else motion(c, 60)
def motion(im, r):
    a = np.asarray(im, np.float32); out = np.zeros_like(a)
    for s in range(-r, r + 1, 6): out += np.roll(a, s, 1)
    return Image.fromarray((out / len(range(-r, r + 1, 6))).astype(np.uint8))

# ---------- order the flips by backdrop colour (a colour sweep reads as intentional) ----------
allk = [('h', n) for n in HOOD] + [('s', n) for n in SWEAT]
HERO = [('s', 90), ('s', 52), ('s', 161), ('s', 119)]
HOOK, HOOK2, DROP = ('h', 48), ('h', 61), ('h', 87)
pool = [k for k in allk if k not in HERO + [HOOK, HOOK2, DROP]]
pool.sort(key=lambda k: bg_hue(k)[0])
burst1 = pool[0::2][:32]; burst2 = pool[1::2][::-1][:36]

frames = []                                              # list of callables f(i) -> PIL image (+text drawn later)
def add(n, fn): frames.extend([(fn, i) for i in range(n)])
# A hook: 2 beats
add(2 * BEAT, lambda i: (lambda im: (caption(im, ["WE DON'T", 'SAY IT.'], i - 2, 230, 118), tag(im, 'DEAR MUSIC  |  oversized hoodie', i + 6), im)[2])(framed(img(HOOK), 1 + .05 * i / 24)))
# B: 2 beats
add(2 * BEAT, lambda i: (lambda im: (caption(im, ['WE WEAR IT.'], i, 260, 124, 4), tag(im, 'DISAPPOINTED  |  oversized hoodie', i + 6), im)[2])(framed(img(HOOK2), 1.05 - .05 * i / 24)))
# C: burst 1, 32 shots x 3 frames, zoom pulse on every beat
for j, k in enumerate(burst1):
    add(3, lambda i, k=k, j=j: cover(img(k), 1.0 + .07 * max(0, 1 - ((j * 3 + i) % BEAT) / 6), .52))
# D: 4 heroes x 2 beats, whip between
NAMES = ['HANG ON!  |  oversized sweatshirt', 'DISAPPOINTED  |  oversized sweatshirt', 'MY THERAPIST  |  oversized sweatshirt', 'JOMO  |  oversized sweatshirt']
CAPS = [['FOR THE', 'OVERTHINKERS'], ['FOR THE', 'PROFESSIONALLY', 'DISAPPOINTED'], ["FOR YOUR", "THERAPIST'S", 'FAVOURITE'], ['FOR THE', 'JOYFULLY', 'ABSENT']]
for h, (k, cap) in enumerate(zip(HERO, CAPS)):
    def hero(i, k=k, cap=cap, h=h):
        im = framed(img(k), 1.0 + .06 * i / 24)
        caption(im, cap, i - 1, 120 if len(cap) == 3 else 230, 92, 3); tag(im, NAMES[h], i); return im
    def tr(i, k=k, h=h):
        if h == 0: return cover(img(burst1[-1]))
        a = framed(img(HERO[h - 1]), 1.06); b = framed(img(k)); return whip(a, b, i, 4, h % 2 == 1)
    add(4, tr); add(2 * BEAT - 4, hero)
# E: burst 2, faster (2 frames)
for j, k in enumerate(burst2):
    add(2, lambda i, k=k, j=j: cover(img(k), 1.0 + .07 * max(0, 1 - ((j * 2 + i) % BEAT) / 6), .52))
# F: drop / hold 3 beats with stacked words on the beat
add(3 * BEAT, lambda i: (lambda im: (caption(im, ['HOODIES.'], i, 1630, 104), caption(im, ['SWEATSHIRTS.'], i - BEAT, 1740, 104),
                                     caption(im, ['ATTITUDE INCLUDED.'], i - 2 * BEAT, 300, 92), im)[3])(framed(img(DROP), 1.0 + .08 * i / 36)))
# G: end card 4 beats
def endc(i):
    im = Image.new('RGB', (W, H), (10, 10, 10)); d = ImageDraw.Draw(im)
    sc = 1 + .3 * max(0, 1 - i / 5); f = FB(int(170 * sc))
    d.text((W / 2, H / 2 - 40), 'MOCKERS', font=f, fill=YEL, anchor='mm')
    if i > 10: d.text((W / 2, H / 2 + 90), "wear what you'd never say.", font=FB(54, 500), fill=(235, 235, 235), anchor='mm')
    if i > 22: d.text((W / 2, H / 2 + 170), 'mockers.shop', font=FB(46, 600), fill=YEL, anchor='mm')
    return im
add(4 * BEAT, endc)

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for fn, i in frames: enc.stdin.write(grade(fn(i)).tobytes())
enc.stdin.close(); enc.wait(); print(OUT, len(frames), 'frames', len(frames) / FPS, 's', 'beats', len(frames) / BEAT)
