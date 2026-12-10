#!/usr/bin/env python3
"""DEC26 new video ads (10 Dec): real Placeit footage/photos from the owner + Fredoka #FBCD06 captions.
Renders 1080x1920 30fps silent MP4s. Text is kept inside the 4:5 centre crop (y 300-1600) so feed crops keep it.
  python3 build_videos.py <images_dir> <uploads_dir> <font_dir> <out_dir>
Edit the SCENES copy below and re-run to change any text."""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

IMG, UP, FONT, OUT = sys.argv[1:5]
W, H, FPS = 1080, 1920, 30
Y = (251, 205, 6); WH = (255, 255, 255); BG = (20, 20, 20)
F = lambda w, s: ImageFont.truetype(f"{FONT}/fredoka{w}.ttf", s)
CLIP = {"oldpeople": f"{UP}/70e678ae-by.mp4",
        "sameshit_woman": f"{UP}/2ac9acea-gildan-pullover-hoodie-video-of-a-cropped-face-woman-with-a-homemade-feel-style-8182v.mp4",
        "sameshit_hanger": f"{UP}/e51ac661-video-of-a-pullover-hoodie-by-comfort-colors-placed-on-a-wooden-hanger-9039v.mp4"}

def cover(im, z=1.0, fx=.5, fy=.5):
    w, h = im.size; s = max(W / w, H / h) * z
    nw, nh = int(w * s + .5), int(h * s + .5); im = im.resize((nw, nh), Image.LANCZOS)
    x = min(max(int(fx * nw - W / 2), 0), nw - W); y = min(max(int(fy * nh - H / 2), 0), nh - H)
    return im.crop((x, y, x + W, y + H))

def wrap(d, text, font, maxw):
    out, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = word
    return out + [cur]

def caption(fr, text, size=74, top=330, sub=None):
    """yellow Fredoka caption on a dark rounded band, left-aligned with 72px gutter"""
    d = ImageDraw.Draw(fr, "RGBA"); f = F(700, size); lines = wrap(d, text, f, W - 2 * 72 - 40)
    lh = int(size * 1.12); hh = lh * len(lines) + 44
    fs = F(500, 40); sl = wrap(d, sub, fs, W - 2 * 72 - 40) if sub else []
    hh += len(sl) * 52 + (16 if sl else 0)
    d.rounded_rectangle((52, top, W - 52, top + hh), 28, fill=(20, 20, 20, 205))
    y = top + 22
    for l in lines: d.text((92, y), l, font=f, fill=Y); y += lh
    y += 16
    for l in sl: d.text((92, y), l, font=fs, fill=WH); y += 52
    return fr

def chip(fr, text, top=1430):
    d = ImageDraw.Draw(fr, "RGBA"); sz = 44
    while d.textlength(text, font=F(600, sz)) > W - 200: sz -= 2
    f = F(600, sz); tw = d.textlength(text, font=f)
    d.rounded_rectangle(((W - tw) / 2 - 34, top, (W + tw) / 2 + 34, top + 78), 39, fill=(20, 20, 20, 215))
    d.text((W / 2, top + 39), text, font=f, fill=WH, anchor="mm")

def sticker(fr):
    d = ImageDraw.Draw(fr, "RGBA"); f = F(700, 40)
    d.rounded_rectangle((W - 72 - 330, 318, W - 72, 396), 39, fill=Y)
    d.text((W - 72 - 165, 357), "4TH ONE FREE", font=f, fill=BG, anchor="mm")

def photo(name, dur, fx, fy, z0=1.0, z1=1.14, **kw):
    src = Image.open(f"{IMG}/{name}").convert("RGB"); n = int(dur * FPS)
    for i in range(n):
        t = i / max(n - 1, 1); e = t * t * (3 - 2 * t)
        yield deco(cover(src, z0 + (z1 - z0) * e, fx, fy), **kw)

def clip(key, start, dur, fx=.5, fy=.5, z=1.0, **kw):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", CLIP[key], "-vf", f"fps={FPS}",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    probe = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                                     "stream=width,height", "-of", "csv=p=0", CLIP[key]]).decode().split(",")
    w, h = int(probe[0]), int(probe[1]); sz = w * h * 3
    while True:
        b = p.stdout.read(sz)
        if len(b) < sz: break
        yield deco(cover(Image.frombytes("RGB", (w, h), b), z, fx, fy), **kw)

def deco(fr, cap=None, sub=None, size=74, label=None, stick=False, top=330):
    if cap: caption(fr, cap, size, top=top, sub=sub)
    if label: chip(fr, label)
    if stick: sticker(fr)
    return fr

def endcard(dur, lines):
    fr = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(fr)
    y = 470
    for text, w, size, col, gap in lines:
        f = F(w, size)
        for l in wrap(d, text, f, W - 160):
            d.text((W / 2, y), l, font=f, fill=col, anchor="ma"); y += int(size * 1.12)
        y += gap
    for _ in range(int(dur * FPS)): yield fr

def render(name, scenes):
    out = f"{OUT}/{name}.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                          "-preset", "medium", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = 0; keep = []
    for sc in scenes:
        first = None
        for fr in sc:
            if first is None: first = fr.copy()
            p.stdin.write(fr.tobytes()); n += 1
        keep.append(first)
    p.stdin.close(); p.wait()
    # contact sheet of each scene's first frame (+ the scene's last for the end card)
    th = [k.resize((270, 480)) for k in keep]; S = Image.new("RGB", (270 * len(th), 480), WH)
    for i, t in enumerate(th): S.paste(t, (270 * i, 0))
    S.save(f"{OUT}/{name}_scenes.jpg", quality=88)
    print(out, n / FPS, "s")

OFFER_END = [("BUY 3 HOODIES", 700, 96, Y, 0), ("OR SWEATSHIRTS", 700, 96, Y, 40),
             ("GET THE 4TH", 600, 80, WH, 0), ("FREE", 700, 210, Y, 50),
             ("Until 31 Dec · Free shipping all over Egypt · Cash on delivery", 500, 44, WH, 60),
             ("MOCKERS.SHOP", 700, 72, Y, 0)]

# 1) GIFT reel (women 35-54 buying for him; replaces the AI-photo draft DAHdSoamr2E)
render("V1_gift_reel", [
    photo("79.webp", 2.6, .55, .45, 1.0, 1.10, cap="Still no gift for him?", size=96),
    clip("oldpeople", 0.0, 3.2, .5, .42, cap="For the one who just turned 30. Again."),
    clip("sameshit_woman", 0.3, 3.0, .5, .45, cap="For the one with the same New Year's resolution. Every year.", top=1180),
    photo("74.webp", 2.6, .45, .47, 1.0, 1.16, cap="For the one who thinks he's hilarious."),
    photo("69.webp", 2.6, .43, .37, 1.1, 1.45, cap="For the one whose favourite hobby is napping."),
    endcard(3.8, [("Gift", 700, 150, WH, 0), ("sorted.", 700, 150, Y, 60),
                  ("Buy 3 hoodies or sweatshirts, get the 4th FREE", 600, 56, WH, 30),
                  ("Order by 24 Dec to get it before New Year", 500, 44, WH, 10),
                  ("Free shipping · Cash on delivery", 500, 44, WH, 60), ("MOCKERS.SHOP", 700, 72, Y, 0)])])

# 2) OFFER reel (broad 22-45): offer hook, fast design cuts, offer end card
render("V2_buy3_get4th_free", [
    clip("sameshit_hanger", 0.0, 2.4, .5, .5, cap="Buy 3. The 4th one is on us.", sub="Hoodies & sweatshirts · until 31 Dec", size=96),
    photo("74.webp", 1.5, .45, .47, 1.08, 1.22, label="FUNNY HOW?", stick=True),
    photo("69.webp", 1.5, .43, .37, 1.25, 1.5, label="I'M AN INTO-RESTING PERSON", stick=True),
    photo("76.webp", 1.5, .5, .66, 1.3, 1.6, label="WHERE DO YOU SEE YOURSELF IN FIVE BEERS?", stick=True),
    clip("oldpeople", 0.4, 1.9, .5, .42, label="IT'S WEIRD BEING THE SAME AGE AS OLD PEOPLE", stick=True),
    photo("79.webp", 1.5, .55, .45, 1.05, 1.18, label="SAME SHIT DIFFERENT YEAR", stick=True),
    endcard(3.6, OFFER_END)])
