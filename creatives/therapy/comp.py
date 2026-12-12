"""THERAPY mockups on the cleaned male blanks A/B (same pipeline as redo3). Usage: comp.py <width/garment> <top below neck /garment>"""
import sys,os;sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
N='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/nud/clean/'
G={'A_sw':(445,517,752),'A_hd':(450,518,765),'B_sw':(445,508,874),'B_hd':(455,513,868)}
COLS={'sw':['offwhite','black','darkblue','darkgreen','beetroot'],'hd':['offwhite','black','aegean','irongrey','purple']}
R,T=float(sys.argv[1]),float(sys.argv[2])
os.makedirs('out',exist_ok=True)
for k,(ny,cx,gw) in G.items():
    m,g=k.split('_')
    for c in COLS[g]:
        art=Image.open('art_black.png' if c=='offwhite' else 'art_yellow.png').convert('RGBA')
        W=round(R*gw);h=round(art.height*W/art.width);top=round(ny+T*gw)
        im=place(Image.open(f'{N}{k}_{c}.png').convert('RGB'),art.resize((W,h),Image.LANCZOS),cx-W//2,top,tone=0.98,mute=0.03,shade=1.1,weave=0.15,soften=0.3,displace=0.8)
        im.save(f'out/{k}_{c}.jpg',quality=93)
for g in ['hd','sw']:
    fs=[f'out/{m}_{g}_{c}.jpg' for m in 'AB' for c in COLS[g]]
    s=Image.new('RGB',(5*410,2*615),'white')
    for i,f in enumerate(fs): s.paste(Image.open(f).resize((410,615)),((i%5)*410,(i//5)*615))
    s.save(f'sheet_{g}.jpg',quality=85)
