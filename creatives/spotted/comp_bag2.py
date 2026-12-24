"""A LOT TO CARRY on the yellow duffle in base/carousel.png (spotted post 24 Dec).
Art = duffle artwork (yellow ink on navy) keyed, recoloured to the dark-grey ink of the yellow bag product photo,
rotated along the bag axis, placed with print_realism. python3 comp_bag.py W CX CY ANGLE out.png"""
import sys; sys.path.insert(0, '/home/user/mockers')
import numpy as np, print_realism as pr
from PIL import Image
W, CX, CY, ANG = map(float, sys.argv[1:5]); out = sys.argv[5]
src = Image.open('/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/tote/duf/return-to-therapist_0.jpg').convert('RGB')
a = np.asarray(src).astype(float); bg = np.median(a[:40, :40].reshape(-1, 3), 0)
d = np.sqrt(((a - bg) ** 2).sum(-1)); al = np.clip((d - 20) / 60, 0, 1)
ink = np.zeros(a.shape[:2] + (4,), np.uint8); ink[..., :3] = (45, 45, 42); ink[..., 3] = (al * 255).astype(np.uint8)
art = Image.fromarray(ink, 'RGBA'); art = art.crop(art.getchannel('A').point(lambda v: 255 if v > 100 else 0).getbbox())
SS = 2; w = int(W * SS); art = art.resize((w, int(art.height * w / art.width)), Image.LANCZOS).rotate(-ANG, resample=Image.BICUBIC, expand=True)
import os; b = Image.open(os.environ.get('BASE', 'base/carousel.png')).convert('RGB'); B = b.resize((b.width * SS, b.height * SS), Image.LANCZOS)
r = pr.place(B, art, int(CX * SS - art.width / 2), int(CY * SS - art.height / 2), tone=0.9)
r.resize(b.size, Image.LANCZOS).save(out)
