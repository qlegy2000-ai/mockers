"""MOCKERS 'wordmark' reel v1 (owner refs 13 Dec: @whodesignofficial BLACK EDITION + @drench.bottles).
Big locked MOCKERS wordmark, hard cuts on a 120 bpm grid through our REAL product photos (store images),
depth (model in front of the wordmark), swiss-grid micro type in our voice, design-slogan panels, offer end card.
Usage: python3 build.py <workdir with hi/*.png + mask/*.png + Fredoka.ttf> <out.mp4>"""
import sys, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30
WD = sys.argv[1]; OUT = sys.argv[2]
YEL = (251, 205, 6); NAVY = (14, 20, 38); CREAM = (237, 230, 214)
MONO = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Regular.ttf'
MONOB = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'

def fred(size, style='Bold'):
    f = ImageFont.truetype(os.path.join(WD, 'Fredoka.ttf'), size); f.set_variation_by_name(style); return f
mono = ImageFont.truetype(MONO, 24); monob = ImageFont.truetype(MONOB, 24)

# ---- timeline: (kind, arg, seconds, depth, caption bottom-left, caption bottom-right)
T = [
 ('photo', 29,  1.00, True,  'N°01  OLD PEOPLE', 'OVERSIZED SWEATSHIRT'),
 ('photo', 135, 0.50, False, 'N°02  THE NICEST ASSHOLE', 'OVERSIZED SWEATSHIRT'),
 ('photo', 133, 0.50, True,  'N°03  THE ROLLING EYES', 'OVERSIZED SWEATSHIRT'),
 ('photo', 45,  0.50, False, "N°04  MY WIFE ISN'T", 'BACK PRINT'),
 ('panel', 'REALITY CALLED.\nI HUNG UP.', 0.75, False, 'N°05', ''),
 ('photo', 100, 0.50, True,  'N°05  REALITY CALLED', 'OVERSIZED SWEATSHIRT'),
 ('photo', 102, 0.50, False, 'N°05  REALITY CALLED', 'OVERSIZED SWEATSHIRT'),
 ('panel', "I'M THE NICEST\nASSHOLE YOU'LL\nEVER MEET.", 0.75, False, 'N°02', ''),
 ('photo', 137, 0.50, False, 'N°02  THE NICEST ASSHOLE', 'OVERSIZED SWEATSHIRT'),
 ('photo', 16,  0.333, False, 'N°06  JOMO', 'OVERSIZED HOODIE'),
 ('photo', 19,  0.333, False, 'N°06  JOMO', 'OVERSIZED HOODIE'),
 ('photo', 18,  0.334, False, 'N°06  JOMO', 'OVERSIZED HOODIE'),
 ('photo', 84,  0.50, False, 'N°07  SORRY PRINCESS', 'BACK PRINT'),
 ('photo', 87,  0.50, False, 'N°07  SORRY PRINCESS', 'BACK PRINT'),
 ('photo', 47,  0.50, False, "N°04  MY WIFE ISN'T", 'BACK PRINT'),
 ('photo', 49,  0.50, False, "N°04  MY WIFE ISN'T", 'BACK PRINT'),
 ('panel', 'READ THE ROOM.\nWEAR THE\nOPINION.', 0.75, False, 'N°00', ''),
 ('photo', 128, 0.50, False, 'N°08  TRUST THE PROCESS', 'OVERSIZED SWEATSHIRT'),
 ('photo', 106, 0.50, False, 'N°09  NATURALLY INTROVERTED', 'OVERSIZED SWEATSHIRT'),
 ('photo', 153, 0.50, False, 'N°10  PROS & CONS', 'OVERSIZED SWEATSHIRT'),
 ('photo', 31,  0.75, True,  'N°01  OLD PEOPLE', 'OVERSIZED SWEATSHIRT'),
 ('end', None, 3.00, False, '', ''),
]

HEAD_Y = 470   # the head sits on the wordmark band, so the wordmark never covers the print
def cover(im, cx_frac=0.5, hy_frac=0.2, scale=1.06):
    """crop to 9:16, person centred in x, head point (hy_frac of image height) placed at HEAD_Y; oversized for the push-in."""
    w, h = im.size; tw, th = int(W * scale), int(H * scale)
    s = max(tw / w, th / h); im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
    w, h = im.size; l = int(min(max(0, cx_frac * w - tw / 2), w - tw))
    t = int(min(max(0, hy_frac * h - HEAD_Y * scale), h - th))
    return im.crop((l, t, l + tw, t + th))

def grade(im):
    im = ImageEnhance.Color(im).enhance(0.78); im = ImageEnhance.Contrast(im).enhance(1.10)
    a = np.asarray(im).astype(np.float32)
    lum = a.mean(2, keepdims=True) / 255
    a = a * (1 - 0.10 * (1 - lum)) + np.array([0, 4, 14]) * (1 - lum)   # cool shadows
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    v = 1 - 0.35 * (((xx / a.shape[1] - .5) ** 2 + (yy / a.shape[0] - .5) ** 2) / .5)
    return Image.fromarray(np.clip(a * v[..., None], 0, 255).astype(np.uint8))

def prep_photo(i):
    im = Image.open(f'{WD}/hi/{i}.png').convert('RGB'); m = Image.open(f'{WD}/mask/{i}.png').convert('L')
    ma = np.asarray(m) > 128; ys, xs = np.where(ma)
    cx = xs.mean() / ma.shape[1] if len(xs) else .5
    hy = (ys.min() + 0.06 * (ys.max() - ys.min())) / ma.shape[0] if len(ys) else .2
    return grade(cover(im, cx, hy)), cover(m, cx, hy)

WM = fred(210, 'Bold')
def wordmark_layer(color=YEL):
    L = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(L)
    bb = d.textbbox((0, 0), 'MOCKERS', font=WM); tw = bb[2] - bb[0]
    d.text(((W - tw) / 2 - bb[0], 400 - bb[1]), 'MOCKERS', font=WM, fill=color)
    return L

def grid_layer(bl, br, t, ink=CREAM):
    L = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(L); c = ink + (110,)
    for x in (72, W - 72): d.line([(x, 0), (x, H)], fill=c, width=1)
    for y in (250, H - 300): d.line([(0, y), (W, y)], fill=c, width=1)
    tc = ink + (235,)
    d.text((88, 150), 'MOCKERS®\nDEPT. OF UNSOLICITED OPINIONS', font=mono, fill=tc, spacing=6)
    d.text((W - 88, 150), f'CAIRO / EG\nT+{t:05.2f}', font=mono, fill=tc, spacing=6, anchor='ra', align='right')
    d.text((88, H - 280), bl, font=monob, fill=tc)
    d.text((W - 88, H - 280), br, font=mono, fill=tc, anchor='ra')
    d.text((88, H - 240), 'WARNING: MAY CAUSE EYE-ROLLS', font=mono, fill=ink + (170,))
    r = 14; d.ellipse([W - 88 - 2 * r, 268, W - 88, 268 + 2 * r], outline=tc, width=2)   # register mark
    d.line([(W - 88 - r, 262), (W - 88 - r, 268 + 2 * r + 6)], fill=tc, width=1)
    return L

def panel(text, bl, t):
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im); f = fred(112, 'SemiBold')
    d.multiline_text((90, 820), text, font=f, fill=YEL, spacing=18)
    im = im.convert('RGBA'); im.alpha_composite(grid_layer(bl, 'FROM THE CATALOGUE', t)); return im.convert('RGB')

def endcard(t, k):
    im = Image.new('RGB', (W, H), NAVY).convert('RGBA'); im.alpha_composite(wordmark_layer())
    d = ImageDraw.Draw(im)
    lines = [('OVERSIZED HOODIES & SWEATSHIRTS', fred(50, 'SemiBold'), CREAM),
             ('Buy 3, get the 4th FREE', fred(76, 'Bold'), YEL),
             ('Free tee with any 2', fred(60, 'Medium'), YEL),
             ('Free delivery  •  Cash on delivery', fred(48, 'Medium'), CREAM),
             ('until 31 Dec  —  mockers.shop', fred(48, 'Medium'), CREAM)]
    y = 760
    for n, (s, f, c) in enumerate(lines):
        if k < 1 + n: break                       # lines stack in on consecutive 8ths
        bb = d.textbbox((0, 0), s, font=f); d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y), s, font=f, fill=c)
        y += (bb[3] - bb[1]) + 46
    im.alpha_composite(grid_layer('SAY LESS. WEAR IT.', 'MOCKERS.SHOP', t)); return im.convert('RGB')

rng = np.random.default_rng(7)
def grain(im, amt=7):
    a = np.asarray(im).astype(np.int16); n = rng.integers(-amt, amt + 1, (H, W, 1), dtype=np.int16)
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))

ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-i', f'{WD}/beat.wav', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p',
                       '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
t0 = 0.0; WML = wordmark_layer()
for kind, arg, dur, depth, bl, br in T:
    n = round(dur * FPS)
    if kind == 'photo': base, mask = prep_photo(arg)
    for k in range(n):
        t = t0 + k / FPS
        if kind == 'photo':
            s = 1 + 0.04 * k / max(n - 1, 1); cw, ch = int(base.width / s), int(base.height / s)
            l, tp = (base.width - cw) // 2, (base.height - ch) // 2
            fr = base.crop((l, tp, l + cw, tp + ch)).resize((W, H), Image.BILINEAR).convert('RGBA')
            fr.alpha_composite(WML)
            if True:   # the model stands in front of the wordmark
                mk = mask.crop((l, tp, l + cw, tp + ch)).resize((W, H), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.2))
                ph = base.crop((l, tp, l + cw, tp + ch)).resize((W, H), Image.BILINEAR)
                fr.paste(ph, (0, 0), mk)
            if t < 2.0:   # hook line under the wordmark for the first 2 s
                d = ImageDraw.Draw(fr); f = fred(64, 'SemiBold'); s2 = 'Say less. Wear it.'
                bb = d.textbbox((0, 0), s2, font=f); d.text(((W - (bb[2] - bb[0])) / 2, 1500), s2, font=f, fill=CREAM, stroke_width=0)
            fr.alpha_composite(grid_layer(bl, br, t)); fr = fr.convert('RGB')
        elif kind == 'panel': fr = panel(arg, bl, t)
        else: fr = endcard(t, int(k / (FPS * 0.25)))
        if k < 2 and kind != 'photo': fr = Image.blend(fr, Image.new('RGB', (W, H), CREAM), 0.55 if k == 0 else 0.2)   # flash on section change
        ff.stdin.write(grain(fr).tobytes())
    t0 += n / FPS
ff.stdin.close(); ff.wait(); print('wrote', OUT, round(t0, 2), 's')
