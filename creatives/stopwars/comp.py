"""STOP WARS redo (owner 12 Dec: sweatshirt colours inaccurate; Regular Fit new mockups fake, off-centre, too small).
ONE image per colour, men + women mixed. Sweatshirt: our clean blanks (A man / models_clean). Regular: MBF front blanks (M1, approved 9 Dec),
print 0.45 x chest (max), top neck + 0.30 x chest, centred on chest x; Black keeps the owner's older photo (woman)."""
import sys,os,json;sys.path.insert(0,'/home/user/mockers')
import numpy as np
from PIL import Image
from print_realism import place
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/'
NC=json.load(open('/home/user/mockers/catalog-build/hoodie_sweat_neck_centres.json'))
art=Image.open('art_raw.png').convert('RGBA'); a=np.array(art)[...,3]>128; ys,xs=np.where(a); art=art.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
R=float(sys.argv[1]); T=float(sys.argv[2])
os.makedirs('new',exist_ok=True)
def put(base,W,x,top,weave): return place(base,art.resize((W,round(art.height*W/art.width)),Image.LANCZOS),x-W//2,top,tone=0.95,mute=0.06,shade=1.25,weave=weave,soften=0.5,displace=1.2)
# sweatshirt: man A on Dark Blue, site blanks elsewhere
ny,cx,gw=445,517,752
im=put(Image.open(S+'nud/clean/A_sw_darkblue.png').convert('RGB'),round(R*gw),cx,round(ny+T*gw),0.35); im.save('new/stop-wars-sweatshirt__DarkBlue.jpg',quality=93)
NECK={'Offwhite':861,'Black':790,'DarkGreen':855,'BeetrootPurple':875}
for c,ny in NECK.items():
    b=Image.open(f'{S}models_clean/sw_{c}.png').convert('RGBA'); base=Image.new('RGB',b.size,'white'); base.paste(b,mask=b.split()[-1])
    gw=490/0.36*0.9; x=1207 if c=='Black' else NC['Sweatshirt|'+c]
    im=put(base,round(R*gw),x,round(ny+T*gw),0.35); H=im.height; w=round(H*2/3); l=min(max(0,x-w//2),im.width-w)
    im.crop((l,0,l+w,H)).save(f'new/stop-wars-sweatshirt__{c}.jpg',quality=93)
# regular fit: M1 front blanks
for c in ['AegeanBlue','Burgundy','Black']:
    base=Image.open(f'blanks/rf3_{c}.png').convert('RGB')
    im=put(base,round(0.45*390),506,round(469+0.30*390),0.35); im.save(f'new/stop-wars-regular-fit-t-shirt__{c}.jpg',quality=93)
fs=sorted(os.listdir('new')); s=Image.new('RGB',(len(fs)*300,450),'white')
for k,f in enumerate(fs): s.paste(Image.open('new/'+f).resize((300,450)),(k*300,0))
s.save('sheet.jpg',quality=85); print(fs)
