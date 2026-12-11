import sys,os;sys.path.insert(0,'/home/user/mockers')
from PIL import Image;import numpy as np
from print_realism import place
N='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/nud/clean/'
G={'A_sw':(445,517,752),'A_hd':(450,518,765),'B_sw':(445,508,874),'B_hd':(455,513,868)}
COLS={'sw':['offwhite','black','darkblue','darkgreen','beetroot'],'hd':['offwhite','black','aegean','irongrey','purple']}
# design: art, width/garment, top-of-print below neck / garment, colours excluded
D={'mf':('mf.png',float(sys.argv[1]),float(sys.argv[2]),[]),
   'duck':('duck_dark.png',float(sys.argv[3]),float(sys.argv[4]),[]),
   'boobs':('boobs.png',float(sys.argv[5]),float(sys.argv[6]),['offwhite'])}
os.makedirs('out',exist_ok=True)
for d,(af,R,T,ex) in D.items():
    art=Image.open(af).convert('RGBA');al=np.array(art)[...,3]>128;ys,xs=np.where(al);art=art.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    for k,(ny,cx,gw) in G.items():
        m,g=k.split('_')
        for c in COLS[g]:
            if c in ex: continue
            if d=='duck': art=Image.open('duck_light.png' if c=='offwhite' else 'duck_dark.png').convert('RGBA'); art=art.crop(art.getbbox())
            W=round(R*gw);h=round(art.height*W/art.width);top=round(ny+T*gw)
            im=place(Image.open(f'{N}{k}_{c}.png').convert('RGB'),art.resize((W,h),Image.LANCZOS),cx-W//2,top,tone=0.98,mute=0.03,shade=1.1,weave=0.15,soften=0.3,displace=0.8)
            im.save(f'out/{d}_{k}_{c}.jpg',quality=93)
    for g in ['hd','sw']:
        fs=[f'out/{d}_{m}_{g}_{c}.jpg' for m in 'AB' for c in COLS[g] if c not in ex]
        n=len(fs)//2;s=Image.new('RGB',(n*410,2*615),'white')
        for i,f in enumerate(fs): s.paste(Image.open(f).resize((410,615)),((i%n)*410,(i//n)*615))
        s.save(f'sheet_{d}_{g}.jpg',quality=85)
