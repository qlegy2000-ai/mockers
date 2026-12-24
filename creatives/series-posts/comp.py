import sys; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
import numpy as np, print_realism as pr
base, art, out = sys.argv[1:4]; cx, top, W = map(float, sys.argv[4:7])
a = Image.open(art).convert('RGBA'); a = a.crop(a.getchannel('A').point(lambda v:255 if v>128 else 0).getbbox())
SS=2; b = Image.open(base).convert('RGB'); B = b.resize((b.width*SS, b.height*SS), Image.LANCZOS)
w = int(W*SS); h = int(a.height*w/a.width); a = a.resize((w,h), Image.LANCZOS)
import os
ang=float(os.environ.get('ANG','0'))
if ang:
    h0=a.height; a=a.rotate(ang, resample=Image.BICUBIC, expand=True); top=top-(a.height-h0)/2/SS; w=a.width
r = pr.place(B, a, int(cx*SS - w/2), int(top*SS), tone=float(os.environ.get("TONE","0.93")))
r.resize(b.size, Image.LANCZOS).save(out); print('print h', h/SS)
