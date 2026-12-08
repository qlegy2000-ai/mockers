import sys,os; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
art=Image.open('art.png')
W=276; H=round(W*art.height/art.width); art_r=art.resize((W,H),Image.LANCZOS)
cx,top=494,582
os.makedirs('out',exist_ok=True)
for f in sorted(os.listdir('blanks')):
    n=f[:-4]; base=Image.open('blanks/'+f).convert('RGB')
    light = n in ('tee_White','sw_Offwhite')
    out=place(base,art_r,cx-W//2,top, opacity=0.95 if light else 0.93)
    out.save(f'out/{n}.jpg',quality=93)
print(W,H)
