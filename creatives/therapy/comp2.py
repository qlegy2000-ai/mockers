"""THERAPY v2: model A (cleaned male blanks, hoodie print raised) + model C (models_clean site blanks, a different person per colour).
Curly-haired model B dropped (owner 12 Dec: never use him again). Usage: comp2.py <hd_T> <sw_T>"""
import sys,os,json;sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/'
N=S+'nud/clean/'; MC=S+'models_clean/'
NC=json.load(open('/home/user/mockers/catalog-build/hoodie_sweat_neck_centres.json'))
R=0.33; HT,ST=float(sys.argv[1]),float(sys.argv[2])
GA={'sw':(445,517,752),'hd':(450,518,765)}
COLS={'sw':[('offwhite','Offwhite'),('black','Black'),('darkblue','DarkBlue'),('darkgreen','DarkGreen'),('beetroot','BeetrootPurple')],
      'hd':[('offwhite','Offwhite'),('black','Black'),('aegean','AegeanBlue'),('irongrey','IronGrey'),('purple','Purple')]}
# models_clean geometry, from the approved MILLENNIALS redo (0.36 x garment = hd 230 / sw 490; top hd 520 / sw 1100)
GC={'hd':(230/0.36,int(sys.argv[3]) if len(sys.argv)>3 else 520),'sw':(490/0.36,int(sys.argv[4]) if len(sys.argv)>4 else 1100)}
def art(c): return Image.open('art_black.png' if c=='offwhite' else 'art_yellow.png').convert('RGBA')
os.makedirs('out2',exist_ok=True)
for g in ['hd','sw']:
    T=HT if g=='hd' else ST
    for c,C in COLS[g]:
        ny,cx,gw=GA[g]; a=art(c); W=round(R*gw); h=round(a.height*W/a.width)
        im=place(Image.open(f'{N}A_{g}_{c}.png').convert('RGB'),a.resize((W,h),Image.LANCZOS),cx-W//2,round(ny+T*gw),tone=0.98,mute=0.03,shade=1.1,weave=0.15,soften=0.3,displace=0.8)
        im.save(f'out2/A_{g}_{c}.jpg',quality=93)
        b=Image.open(f'{MC}{g}_{C}.png').convert('RGBA'); base=Image.new('RGB',b.size,'white'); base.paste(b,mask=b.split()[-1])
        gwc,top=GC[g]; W=round(R*gwc); h=round(a.height*W/a.width); x=NC[('Hoodie|' if g=='hd' else 'Sweatshirt|')+C]
        im=place(base,a.resize((W,h),Image.LANCZOS),x-W//2,top,tone=0.98,mute=0.03,shade=1.1,weave=0.35,soften=0.3,displace=0.8)
        im.save(f'out2/C_{g}_{c}.jpg',quality=93)
    s=Image.new('RGB',(5*400,2*600),'white')
    for i,(c,_) in enumerate(COLS[g]):
        for j,m in enumerate('AC'):
            im=Image.open(f'out2/{m}_{g}_{c}.jpg')
            if m=='C':  # crop the wide site blank to a portrait frame around the person
                cx=NC[('Hoodie|' if g=='hd' else 'Sweatshirt|')+COLS[g][i][1]]; H=im.height; w=round(H*2/3)
                im=im.crop((max(0,cx-w//2),0,max(0,cx-w//2)+w,H))
            s.paste(im.resize((400,600)),(i*400,j*600))
    s.save(f'sheet2_{g}.jpg',quality=85)
