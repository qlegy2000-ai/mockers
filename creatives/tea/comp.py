"""Tea joke mockups. Usage: comp.py <R width frac of garment width> <T top below neck, frac of gw> <items...> e.g. A_hd_black"""
import sys; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/'
GA={'sw':(445,517,752),'hd':(450,518,765)}   # neck y, centre x, garment width on model-A blanks (THERAPY)
R,T=float(sys.argv[1]),float(sys.argv[2])
for it in sys.argv[3:]:
    m,g,c=it.split('_')
    a=Image.open('art/art_black.png' if c=='offwhite' else 'art/art_butter.png').convert('RGBA')
    ny,cx,gw=GA[g]; W=round(R*gw); h=round(a.height*W/a.width)
    im=place(Image.open(f'{S}nud/clean/{it}.png').convert('RGB'),a.resize((W,h),Image.LANCZOS),cx-W//2,round(ny+T*gw),tone=0.98,mute=0.03,shade=1.1,weave=0.15,soften=0.3,displace=0.8)
    import os; os.makedirs('out',exist_ok=True); im.save(f'out/{it}.jpg',quality=93)
    z=im.crop((cx-260,ny-40,cx+260,ny+560)); z.save(f'out/{it}_zoom.jpg',quality=90)
