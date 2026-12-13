"""Tea joke: all colours, one mockup per colour, mixed models.
A = cleaned man-A blanks (nud/clean); C = models_clean site blanks (THERAPY geometry). Width 0.26 x garment width."""
import sys,os,json; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/'
NC=json.load(open('/home/user/mockers/catalog-build/hoodie_sweat_neck_centres.json'))
R=0.26; T={'hd':0.15,'sw':0.24}
GA={'sw':(445,517,752),'hd':(450,518,765)}
GC={'hd':(230/0.36,520),'sw':(490/0.36,1100)}
PLAN=[('hd','Black','A','black'),('hd','Purple','A','purple'),('hd','Offwhite','C',None),('hd','IronGrey','C',None),('hd','AegeanBlue','C',None),
      ('sw','DarkBlue','A','darkblue'),('sw','Offwhite','C',None),('sw','Black','C',None),('sw','DarkGreen','C',None),('sw','BeetrootPurple','C',None)]
os.makedirs('out',exist_ok=True)
import numpy as np
from scipy import ndimage
def knit(img,cx,cy):
    # fine cotton-fleece grain on the garment only (colour-matched to the chest), so flat blanks don't look printed-on-paper
    a=np.asarray(img).astype(np.float32); ref=np.median(a[cy-40:cy+40,cx-40:cx+40].reshape(-1,3),0)
    d=np.sqrt(((a-ref)**2).sum(-1)); m=ndimage.gaussian_filter((d<38).astype(np.float32),2)
    rng=np.random.default_rng(7); n=rng.normal(0,1,a.shape[:2]).astype(np.float32)
    n=ndimage.gaussian_filter(n,0.7)*3.2+ndimage.gaussian_filter(rng.normal(0,1,a.shape[:2]).astype(np.float32),2.5)*2.0
    a+= (n*m)[...,None]; return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
for g,C,m,c in PLAN:
    a=Image.open('art/art_black.png' if C=='Offwhite' else 'art/art_butter.png').convert('RGBA')
    if m=='A':
        ny,cx,gw=GA[g]; W=round(R*gw); top=round(ny+T[g]*gw); base=Image.open(f'{S}nud/clean/A_{g}_{c}.png').convert('RGB'); wv=0.15
    else:
        gw,top=GC[g]; W=round(R*gw); cx=NC[('Hoodie|' if g=='hd' else 'Sweatshirt|')+C]
        b=Image.open(f'{S}models_clean/{g}_{C}.png').convert('RGBA'); base=Image.new('RGB',b.size,'white'); base.paste(b,mask=b.split()[-1]); wv=0.35
        base=knit(base,cx,top+W//2)
    h=round(a.height*W/a.width)
    im=place(base,a.resize((W,h),Image.LANCZOS),cx-W//2,top,tone=0.99,mute=0.0,shade=0.6 if m=='C' else 1.1,opacity=0.97,weave=wv,soften=0.3,displace=0.8)
    if m=='C':  # portrait crop around the person
        H=im.height; w=round(H*2/3); x0=max(0,min(im.width-w,cx-w//2)); im=im.crop((x0,0,x0+w,H))
        cx-=x0
    im.save(f'out/{g}_{C}.jpg',quality=93)
    k=im.width/1024; z=im.crop((int(cx-300*k),int(top-120*k),int(cx+300*k),int(top+600*k))); z.save(f'out/z_{g}_{C}.jpg',quality=88)
    print(g,C,m,im.size,W)
# sheet
for g in ['hd','sw']:
    items=[p for p in PLAN if p[0]==g]; s=Image.new('RGB',(5*400,600+480),'white')
    for i,(_,C,_,_) in enumerate(items):
        s.paste(Image.open(f'out/{g}_{C}.jpg').resize((400,600)),(i*400,0))
        s.paste(Image.open(f'out/z_{g}_{C}.jpg').resize((400,480)),(i*400,600))
    s.save(f'sheet_{g}.jpg',quality=85)
