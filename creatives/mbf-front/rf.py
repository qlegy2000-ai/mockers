import sys; sys.path.insert(0,'/home/user/mockers')
from PIL import Image, ImageDraw
from print_realism import place
def crop_art(p):
    a=Image.open(p).convert('RGBA'); return a.crop(a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox())
blk=crop_art('s26/mbf_black.png'); lime=crop_art('s26/mbf_lime.png')
CX,NECK,CHEST=506,469,390
W=round(0.42*CHEST); TOP=round(NECK+0.30*CHEST)
cols=sys.argv[1:] or ['White','Black']
for c in cols:
    base=Image.open(f'mbf_front/rf/{c}.png').convert('RGB')
    art=blk if c=='White' else lime; h=round(W*art.height/art.width)
    im=place(base,art.resize((W,h),Image.LANCZOS),CX-W//2,TOP,tone=0.98,mute=0.03,shade=1.1,weave=0.35,soften=0.3,displace=0.8)
    im.save(f'mbf_front/Regular_{c}.jpg',quality=93)
    g=im.copy(); d=ImageDraw.Draw(g); d.line([(CX,300),(CX,1000)],fill='red',width=1)
    g.crop((150,350,870,1000)).save(f'mbf_front/rfchk_{c}.jpg',quality=85)
print(W,TOP)
