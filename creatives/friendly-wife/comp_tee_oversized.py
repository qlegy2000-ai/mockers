# Oversized tee back mockups on the site-fit model (owner 8 Dec): same ratios as slide 27
import sys,os; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
art=Image.open('art.png')            # pale ink #DBB774
torso=488; collar=430; cx=471
W=round(0.631*torso); H=round(W*art.height/art.width); top=round(collar+0.305*torso)
art_r=art.resize((W,H),Image.LANCZOS)
os.makedirs('out_os',exist_ok=True)
for f in sorted(os.listdir('os')):
    n=f[:-4]; base=Image.open('os/'+f).convert('RGB')
    out=place(base,art_r,cx-W//2,top, opacity=0.95 if n=='os_White' else 0.93)
    out.save(f'out_os/{n}.jpg',quality=93)
print(W,H,top,top+H)
