# Hoodie BACK prints (SORRY PRINCESS, STONED). Blanks = Canva back-view woman (MAHd_hL7pRk black; colours generated from it), scratch hdback/<Colour>_raw.png 1024x1536.
# Geometry: torso 470, cx 510, print top = 640 (just below the hood tip ~610), same width fractions as backs.py.
import sys,json; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
from tee_art import art
OUT='/home/user/mockers/creatives/colour-redo/new/'
TOR,CX,TOP=470,510,598   # owner 17 Dec: STONED hoodie higher (was 640); hood tip at y 585, print cannot go on the hood
SIZE={'sorry-princess':(0.50,0.78),'stoned':(0.58,0.60)}
cols=sys.argv[1:] or ['Black','Offwhite']
JOBS=[('stoned',c) for c in cols]   # SORRY PRINCESS not sold on hoodies (owner 17 Dec)
done=[]
for d,col in JOBS:
    light=col=='Offwhite'; f=art(d,light); a=Image.open(f).convert('RGBA'); a=a.crop(a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox())
    wf,hf=SIZE[d]; W=round(min(wf*TOR,hf*TOR*a.width/a.height)); H=round(W*a.height/a.width)
    base=Image.open(f'hdback/{col}_raw.png').convert('RGB')
    im=place(base,a.resize((W,H),Image.LANCZOS),CX-W//2,TOP,tone=0.97,mute=0.04,shade=1.15,weave=0.35,soften=0.3,displace=0.8)
    fn=f"{d}-hoodie__{col.replace(' ','')}.jpg"; im.save(OUT+fn,quality=93); done.append([d,'HD',col,fn,f]); print(fn,W,H)
json.dump(done,open(f'/home/user/mockers/creatives/colour-redo/backs_hd_jobs_{"_".join(cols)}.json','w'))
