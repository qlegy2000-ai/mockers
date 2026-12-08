import sys,os; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
art=Image.open('art.png')
W=round(276*1.10); H=round(W*art.height/art.width); art_r=art.resize((W,H),Image.LANCZOS)
cx,top=494,615   # was 582: ~0.08 x torso lower
for c in ['Black','Offwhite','DarkGreen','DarkBlue','Beetroot']:
    base=Image.open(f'blanks/sw_{c}.png').convert('RGB')
    out=place(base,art_r,cx-W//2,top, opacity=0.95 if c=='Offwhite' else 0.93)
    out.save(f'out/sw_{c}.jpg',quality=93)
print(W,H,top,top+H)
