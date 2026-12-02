import sys,json,os;sys.path.insert(0,'/home/user/mockers');sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from print_realism import place
from tee_build import size
S=os.path.dirname(os.path.abspath(__file__))
BIG={'try-me','mommy-issues'}
def compose(art_png,model,col,out,design=None):
    neck,cw,cx=json.load(open(f'{S}/landmarks.json'))[model]
    w=size(art_png)*(1.25 if design in BIG else 1); top=0.28 if design in BIG else 0.20
    base=Image.open(f'{S}/col/{model}_{col}.png').convert('RGB')
    a=Image.open(art_png).convert('RGBA');a=a.crop(a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox())
    pw=w*cw;ph=a.height*pw/a.width;a=a.resize((round(pw),round(ph)),Image.LANCZOS)
    place(base,a,round(cx-pw/2),round(neck+top*cw)).save(out,quality=93);return out
