#!/usr/bin/env python3
"""C retarget carousel (10 Dec): owner's real Placeit photos, 1080x1080, print centred + large, small offer sticker.
  python3 build_carousel.py <images_dir> <uploads_dir> <font_dir> <out_dir>"""
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont
IMG, UP, FONT, OUT = sys.argv[1:5]; S = 1080; Y = (251, 205, 6); BG = (20, 20, 20)
F = lambda w, s: ImageFont.truetype(f"{FONT}/fredoka{w}.ttf", s)
def sq(im, cx, cy, frac):
    w, h = im.size; side = int(min(w, h) * frac)
    x = min(max(int(cx * w - side / 2), 0), w - side); y = min(max(int(cy * h - side / 2), 0), h - side)
    return im.crop((x, y, x + side, y + side)).resize((S, S), Image.LANCZOS)
def sticker(fr):
    d = ImageDraw.Draw(fr); f = F(700, 40)
    d.rounded_rectangle((S - 48 - 330, 48, S - 48, 126), 39, fill=Y)
    d.text((S - 48 - 165, 87), "4TH ONE FREE", font=f, fill=BG, anchor="mm"); return fr
cards = [("C4_1_funny_how", "74.webp", .45, .50, .78), ("C4_2_into_resting", "69.webp", .45, .42, .70),
         ("C4_3_five_beers", "76.webp", .5, .62, .78), ("C4_4_same_shit", "79.webp", .5, .50, .95),
         ("C4_5_into_resting_offwhite", "70.webp", .45, .45, .75)]
for name, f, cx, cy, fr in cards:
    sticker(sq(Image.open(f"{IMG}/{f}").convert("RGB"), cx, cy, fr)).save(f"{OUT}/{name}.jpg", quality=92)
# OLD PEOPLE still from the owner's video (frame at 1.0 s)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.0", "-i", f"{UP}/70e678ae-by.mp4", "-frames:v", "1", f"{OUT}/_op.png"], check=True)
sticker(sq(Image.open(f"{OUT}/_op.png").convert("RGB"), .5, .40, 1.0)).save(f"{OUT}/C4_6_old_people.jpg", quality=92)
# offer end card
fr = Image.new("RGB", (S, S), BG); d = ImageDraw.Draw(fr); y = 190
for t, w, sz, col, gap in [("BUY 3 HOODIES", 700, 92, Y, 0), ("OR SWEATSHIRTS", 700, 92, Y, 30), ("GET THE 4TH", 600, 76, (255,)*3, 0),
                           ("FREE", 700, 190, Y, 40), ("Until 31 Dec · Free shipping · Cash on delivery", 500, 40, (255,)*3, 40), ("MOCKERS.SHOP", 700, 64, Y, 0)]:
    d.text((S / 2, y), t, font=F(w, sz), fill=col, anchor="ma"); y += int(sz * 1.12) + gap
fr.save(f"{OUT}/C4_7_offer.jpg", quality=92)
