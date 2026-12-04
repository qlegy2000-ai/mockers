#!/usr/bin/env python3
"""One-item colour reel (4 Dec 2026): DRUNKIN' Oversized Hoodie in its colours.
Layout idea from the owner's reference (model shot + detail shot side by side, colour dots with the active one
enlarged, copy building word by word, cut every few beats). Mood only, not a copy: Mockers black page,
Fredoka #FBCD06 type (owner rule), real-looking Canva photo mockups from L_HOODIES MOCKUPS SQUARE (no AI product
models). Every colour shown is on sale on the live store (checked 4 Dec).
Cut on a 120 BPM grid (beat = 12 frames at 24 fps) so a 120 BPM sound added in IG/TikTok/Meta lines up.
  python3 colour_split_reel.py <hd dir> <fonts dir> <out.mp4>"""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HD, FONTS, OUT = sys.argv[1:4]
W, H, FPS, BEAT = 1080, 1920, 24, 12
YEL, BG, WH = (251, 205, 6), (13, 13, 13), (238, 238, 238)
FB = lambda s, w=700: ImageFont.truetype(os.path.join(FONTS, f'fredoka-latin-{w}-normal.woff'), s)

DOTS = [('Black', (20, 20, 20)), ('Offwhite', (238, 233, 223)), ('Iron Grey', (92, 92, 96)),
        ('Aegean Blue', (29, 79, 110)), ('Purple', (84, 48, 120))]
# (canva page, colour index) - DRUNKIN' pages in L_HOODIES MOCKUPS SQUARE
SHOTS = [(75, 0), (72, 1), (73, 2), (74, 3), (71, 0), (76, 1), (77, 0)]
SEG = 3 * BEAT                       # 1.5 s per colour shot
COPY = [(['same', 'joke.'], ['every', 'mood.']), (['pick', 'your'], ['hangover.'])]
SUB = ["DRUNKIN' oversized hoodie", '1,599 EGP  ·  5 colours']

def load(n):
    im = Image.open(os.path.join(HD, f'{n:03d}.jpg')).convert('RGB').resize((1080, 1080))
    a = np.asarray(im).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (r > 180) & (g > 70) & (g < 165) & (b < 70) & (r - g > 80)           # orange ink
    m[:300] = False                                                          # skip hair/faces above the chest
    ys, xs = np.nonzero(m)
    x0, x1 = np.percentile(xs, [2, 98]); y0, y1 = np.percentile(ys, [2, 98])
    return im, ((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0)

def rounded(im, r=28):
    mk = Image.new('L', im.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, *im.size), r, fill=255)
    return im, mk

def ease(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3

shots = [(load(n), c) for n, c in SHOTS]
LX, LY, LW, LH = 40, 260, 600, 820          # model card (3:4-ish)
RX, RY, RS = 660, 260, 380                  # detail card (square)

def page(t):
    """t = frame index in the colour section"""
    k = min(t // SEG, len(shots) - 1); i = t - k * SEG
    (im, (cx, cy, pw)), ci = shots[k]
    c = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(c)
    d.text((W / 2, 170), 'MOCKERS', font=FB(64), fill=YEL, anchor='mm')
    # model card: slow push-in, small settle on the cut
    z = 1.0 + .05 * i / SEG + .04 * (1 - ease(i / 8))
    cw = 1080 * LW / LH / z; ch = 1080 / z
    x0 = np.clip(cx - cw / 2, 0, 1080 - cw); y0 = np.clip(540 - ch / 2, 0, 1080 - ch)
    card, mk = rounded(im.resize((LW, LH), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)))
    c.paste(card, (LX, LY), mk)
    # detail card: the print up close (design IS the product)
    s = max(pw * 1.7, 300) / (1 + .04 * (1 - ease(i / 8)))
    bx = np.clip(cx - s / 2, 0, 1080 - s); by = np.clip(cy - s / 2, 0, 1080 - s)
    card, mk = rounded(im.resize((RS, RS), Image.LANCZOS, box=(bx, by, bx + s, by + s)))
    c.paste(card, (RX, RY), mk)
    # colour dots: active one grows with a ring (animates over 6 frames)
    gx = RX + 30; gy = RY + RS + 70; step = (RS - 60) / (len(DOTS) - 1)
    prev = shots[k - 1][1] if k else ci
    for j, (nm, col) in enumerate(DOTS):
        a = ease(i / 6); act = (j == ci) * a + (j == prev) * (1 - a) if prev != ci else (j == ci)
        rr = 20 + 14 * act; x = gx + j * step
        if act > .05: d.ellipse((x - rr - 8, gy - rr - 8, x + rr + 8, gy + rr + 8), outline=YEL, width=3)
        d.ellipse((x - rr, gy - rr, x + rr, gy + rr), fill=col, outline=(90, 90, 90) if col[0] < 40 else None, width=2)
    d.text((RX + RS / 2, gy + 80), DOTS[ci][0], font=FB(46, 500), fill=WH, anchor='mm')
    # copy: phrase 1 over shots 0-3, phrase 2 over 4-6; words land every beat
    ph = 0 if k < 4 else 1; tp = t - (0 if ph == 0 else 4 * SEG)
    words = [(li, w) for li, line in enumerate(COPY[ph]) for w in line]
    for n_, (li, w) in enumerate(words):
        tt = tp - n_ * BEAT // 2 - 4
        if tt < 0: continue
        a = ease(tt / 5); y = 1260 + li * 150 + 30 * (1 - a)
        x = 56 + sum(d.textlength(ww + ' ', font=FB(140)) for l2, ww in words[:n_] if l2 == li)
        lay = Image.new('L', (W, H), 0); ImageDraw.Draw(lay).text((x, y), w, font=FB(140), anchor='lm', fill=int(255 * a))
        c.paste(Image.new('RGB', (W, H), YEL), (0, 0), lay)
    if tp > 2 * BEAT:
        a = ease((tp - 2 * BEAT) / 6)
        d.text((58, 1600), SUB[ph], font=FB(50, 500), fill=tuple(int(13 + (v - 13) * a) for v in WH), anchor='lm')
    d.text((W / 2, 1800), 'mockers.shop', font=FB(40, 400), fill=(150, 150, 150), anchor='mm')
    return c

def endc(i):
    c = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(c)
    a = ease(i / 8)
    d.text((W / 2, 820 + 40 * (1 - a)), 'MOCKERS', font=FB(int(170 + 20 * (1 - a))), fill=YEL, anchor='mm')
    if i > 6: d.text((W / 2, 960), "DRUNKIN' oversized hoodie", font=FB(54, 500), fill=WH, anchor='mm')
    if i > 12:
        gx = W / 2 - 2 * 70
        for j, (_, col) in enumerate(DOTS):
            d.ellipse((gx + j * 70 - 22, 1080 - 22, gx + j * 70 + 22, 1080 + 22), fill=col, outline=(90, 90, 90), width=2)
    if i > 18: d.text((W / 2, 1200), 'mockers.shop', font=FB(60, 600), fill=WH, anchor='mm')
    return c

rng = np.random.default_rng(7)
def grade(im):
    a = np.asarray(im).astype(np.float32)
    a += rng.normal(0, 3.2, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

N1 = SEG * len(shots); N2 = 4 * BEAT
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                        '-i', '-', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT],
                       stdin=subprocess.PIPE)
for t in range(N1): enc.stdin.write(grade(page(t)).tobytes())
for i in range(N2): enc.stdin.write(grade(endc(i)).tobytes())
enc.stdin.close(); enc.wait()
print('frames', N1 + N2, 'sec', (N1 + N2) / FPS)
