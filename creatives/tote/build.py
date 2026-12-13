"""Black tote mockups (owner 13 Dec): every design that works on dark garments, centred, small-medium.
Run from the scratchpad (art paths are relative): python3 /home/user/mockers/creatives/tote/build.py [design ...]"""
import sys, os, json, re
sys.path.insert(0, '/home/user/mockers')
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as nd
from print_realism import place
from measure_placement import _lab
import tee_art
OUT = '/home/user/mockers/creatives/tote/new'; os.makedirs(OUT, exist_ok=True)
BG = (236, 233, 227); S = 2000

def keyed(path):
    """Artwork with an opaque page colour -> transparent (same method as tee_art.clean)."""
    im = Image.open(path).convert('RGBA'); im = im.crop(im.getchannel('A').getbbox()); a = np.array(im).astype(float); al = a[..., 3]
    if al[[0, -1], :].mean() > 200 and al[:, [0, -1]].mean() > 200:
        bgrgb = np.median(np.concatenate([a[0, :, :3], a[-1, :, :3], a[:, 0, :3], a[:, -1, :3]]), 0)
        dist = np.linalg.norm(_lab(a[..., :3]) - _lab(bgrgb[None, None, :])[0, 0], axis=-1)
        alpha = np.clip((dist - 10) / 28, 0, 1); safe = np.maximum(alpha, 1e-3)[..., None]
        a[..., :3] = np.clip((a[..., :3] - (1 - alpha[..., None]) * bgrgb) / safe, 0, 255); a[..., 3] = al * alpha
    return Image.fromarray(a.astype(np.uint8))

# design -> artwork for DARK garments (None = tee_art map)
SP = {'american-idiot': 'new3/p0010.png', 'same-shit': 'new3/p0012.png', 'nice-try-china': 'newart/p0007.png', 'nudism': 'nud/art_white.png',
      'booooobs': '/home/user/mockers/creatives/redo3/art_boobs.png', 'i-choose-violance': '/home/user/mockers/creatives/redo3/art_duck_dark.png',
      'i-dont-do-therapy-i-cause-it': '/home/user/mockers/creatives/therapy/art_yellow.png',
      'im-friendly-but-my-wife-isnt': '/home/user/mockers/creatives/friendly-wife/artwork_slide28.png',
      'music-by-force': 's26/mbf_lime.png', 'middle-fingers': '/home/user/mockers/creatives/redo3/art_mf.png',
      'a-lot-to-carry': 'tote/duf/a-lot-to-carry_0.jpg', 'my-shit-together': 'tote/duf/my-shit-together_0.jpg'}

def lumkey(path):
    """Light ink on a solid black square -> transparent black."""
    im = Image.open(path).convert('RGBA'); im = im.crop(im.getchannel('A').getbbox()); a = np.array(im).astype(float)
    L = a[..., :3].max(-1); al = np.clip((L - 40) / 60, 0, 1)
    a[..., :3] = np.clip(a[..., :3] / np.maximum(al, 1e-3)[..., None], 0, 255); a[..., 3] *= al
    return Image.fromarray(a.astype(np.uint8))

LUMKEY = {'nice-try-china'}

def art_for(d):
    p = SP.get(d) or tee_art.art(d, False)
    a = lumkey(p) if d in LUMKEY else keyed(p); m = a.getchannel('A').point(lambda v: 255 if v > 128 else 0)
    return a.crop(m.getbbox())

def tote_canvas():
    t = Image.open('tote/tote_clean.png')
    sc = 1820 / t.height; t = t.resize((int(t.width * sc), 1820), Image.LANCZOS)
    cv = Image.new('RGB', (S, S), BG); x0 = (S - t.width) // 2; y0 = (S - t.height) // 2 + 10
    sh = Image.new('L', (S, S), 0); sh.paste(t.getchannel('A'), (x0 + 18, y0 + 26))
    sh = sh.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.35))
    cv = Image.composite(Image.new('RGB', (S, S), (120, 115, 108)), cv, sh)
    cv.paste(t, (x0, y0), t)
    m = np.zeros((S, S), bool); m[y0:y0 + t.height, x0:x0 + t.width] = np.array(t.getchannel('A')) > 128
    w = m.sum(1); top = int(np.argmax(w > 0.8 * w.max())); bot = int(np.nonzero(w > 0.5 * w.max())[0].max())
    rows = np.nonzero(m[top + 200])[0]; l, r = int(rows.min()), int(rows.max())
    return cv, (l, top, r, bot)

SCALE = {'humans': 1.30, 'hang-on': 1.10, 'natural-stupidity': 1.25}  # owner 13 Dec

def compose(cv, box, art, out, k=1.0):
    l, top, r, bot = box; BW, BH = r - l, bot - top
    asp = art.height / art.width
    w = min(0.50, (0.10 / asp) ** 0.5, 0.42 / asp) * BW
    w *= k
    a = art.resize((int(w), int(w * asp)), Image.LANCZOS)
    cx, cy = (l + r) / 2, top + 0.50 * BH  # owner 13 Dec: 0.44 read as too high
    res = place(cv.copy(), a, int(cx - a.width / 2), int(cy - a.height / 2))
    res = res.convert('RGB') if hasattr(res, 'convert') else Image.fromarray(np.asarray(res)[..., :3])
    res.save(out, quality=92)

def pro_canvas():
    """Studio photo generated in Canva from the owner's tote (MAHdmz81NIM, scratch DAHdHqihUWc page 81)."""
    cv = Image.open('/home/user/mockers/creatives/tote/blank_studio.png').convert('RGB')
    m = np.array(cv.convert('L')) < 70
    w = m.sum(1); top = int(np.argmax(w > 0.5 * w.max())); bot = int(np.nonzero(w > 0.5 * w.max())[0].max())
    rows = np.nonzero(m[top + 300])[0]
    return cv, (int(rows.min()), top, int(rows.max()), bot)

if __name__ == '__main__':
    designs = json.load(open('tote/designs.json'))
    if sys.argv[1:]: designs = [d for d in designs if d in sys.argv[1:]]
    cv, box = pro_canvas(); print('body box', box)
    for d in designs:
        try: compose(cv, box, art_for(d), f'{OUT}/{d}.jpg', SCALE.get(d, 1.0)); print('ok', d)
        except Exception as e: print('FAIL', d, e)
