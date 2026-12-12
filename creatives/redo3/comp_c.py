"""Female site-blank (models_clean) mockups for MF / DUCK / BOOOOOBS, replacing curly model B (owner 12 Dec).
One image per colour; women on hoodie Offwhite/Black/IronGrey + sweatshirt Offwhite/DarkGreen/Beetroot, man A elsewhere.
Same ratios as the approved A images (width & top-below-neck as fractions of garment width)."""
import sys,os,json;sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/models_clean/'
NC=json.load(open('/home/user/mockers/catalog-build/hoodie_sweat_neck_centres.json'))
NECK={'hd_Offwhite':397,'hd_Black':397,'hd_IronGrey':398,'sw_Offwhite':861,'sw_DarkGreen':855,'sw_BeetrootPurple':875}
GW={'hd':230/0.36,'sw':490/0.36*0.9}   # garment scale of these blanks (approved MILLENNIALS redo)
D={'middle-fingers':('art_mf.png','art_mf.png',0.30,0.17,[]),
   'i-choose-violance':('art_duck_dark.png','art_duck_light.png',0.21,0.14,[]),
   'booooobs':('art_boobs.png','art_boobs.png',0.17,0.14,['Offwhite'])}
os.makedirs('newC',exist_ok=True)
for d,(adark,alight,R,T,ex) in D.items():
    for g,G in [('hd','hoodie'),('sw','sweatshirt')]:
        for c in ['Offwhite','Black','IronGrey'] if g=='hd' else ['Offwhite','DarkGreen','BeetrootPurple']:
            if c in ex: continue
            art=Image.open(alight if c=='Offwhite' else adark).convert('RGBA'); import numpy as _n; _a=_n.array(art)[...,3]>128; _y,_x=_n.where(_a); art=art.crop((_x.min(),_y.min(),_x.max()+1,_y.max()+1))
            gw=GW[g]; W=round(R*gw); h=round(art.height*W/art.width); top=round(NECK[f'{g}_{c}']+T*gw)
            b=Image.open(f'{S}{g}_{c}.png').convert('RGBA'); base=Image.new('RGB',b.size,'white'); base.paste(b,mask=b.split()[-1])
            x=NC[('Hoodie|' if g=='hd' else 'Sweatshirt|')+c]
            im=place(base,art.resize((W,h),Image.LANCZOS),x-W//2,top,tone=0.98,mute=0.03,shade=1.1,weave=0.35,soften=0.3,displace=0.8)
            H=im.height; w=round(H*2/3); l=min(max(0,x-w//2),im.width-w); im=im.crop((l,0,l+w,H))
            im.save(f'newC/{d}-{G}__{c}__C.jpg',quality=93)
# check sheet: C next to A (same design, same garment) at equal garment scale
fs=sorted(os.listdir('newC')); s=Image.new('RGB',(len(fs)*2*240 if False else 6*480,((len(fs)+5)//6)*360),'white')
for k,f in enumerate(fs):
    c=Image.open('newC/'+f); c=c.resize((240,360))
    af='new/'+f.replace('__C','__A')
    a=Image.open(af).resize((240,360)) if os.path.exists(af) else Image.new('RGB',(240,360),'grey')
    s.paste(a,((k%6)*480,(k//6)*360)); s.paste(c,((k%6)*480+240,(k//6)*360))
s.save('check_C_vs_A.jpg',quality=85); print(fs)
