import sys,os;sys.path.insert(0,'/home/user/mockers')
from PIL import Image,ImageDraw
from print_realism import place
R=float(sys.argv[1]) if len(sys.argv)>1 else 0.31   # print width / garment width
DY=float(sys.argv[2]) if len(sys.argv)>2 else 0.26  # print centre below neck / garment width
# per model+garment: neck-bottom y, centre x, garment width (arms incl.) at print row
G={'A_sw':(445,517,752),'A_hd':(450,518,765),'B_sw':(445,508,874),'B_hd':(455,513,868)}
COLS={'sw':['offwhite','black','darkblue','darkgreen','beetroot'],'hd':['offwhite','black','aegean','irongrey','purple']}
os.makedirs('mout',exist_ok=True);res={}
for k,(ny,cx,gw) in G.items():
    m,g=k.split('_')
    for c in COLS[g]:
        art=Image.open('art_dark.png' if c=='offwhite' else 'art_white.png').convert('RGBA');art=art.crop(art.getbbox())
        W=round(R*gw);h=round(art.height*W/art.width);cy=round(ny+DY*gw)
        im=place(Image.open(f'clean/{k}_{c}.png').convert('RGB'),art.resize((W,h),Image.LANCZOS),cx-W//2,cy-h//2,tone=0.98,mute=0.03,shade=1.1,weave=0.15,soften=0.3,displace=0.8)
        o=f'mout/{k}_{c}.jpg';im.save(o,quality=93);res[o]=gw
for g in ['sw','hd']:
    fs=[f'mout/{m}_{g}_{c}.jpg' for m in 'AB' for c in COLS[g]]
    s=Image.new('RGB',(5*410,2*615),'white')
    for i,f in enumerate(fs): s.paste(Image.open(f).resize((410,615)),((i%5)*410,(i//5)*615))
    s.save(f'sheet_{g}.jpg',quality=88)
# equal garment-scale check vs approved woman set (garment 776) and a tee (615)
tiles=[('/home/user/mockers/creatives/nudism-redo/new/nudism-sweatshirt__black.jpg',776)] if os.path.exists('/home/user/mockers/creatives/nudism-redo/new/nudism-sweatshirt__black.jpg') else []
tiles+=[(f'mout/{k}_black.jpg',G[k][2]) for k in G]
s=Image.new('RGB',(420*len(tiles),420),'white')
for j,(f,gw) in enumerate(tiles):
    i=Image.open(f);k=615/gw;i=i.resize((round(i.width*k),round(i.height*k)))
    cx=i.width//2;cy=int(i.height*0.42);s.paste(i.crop((cx-400,cy-400,cx+400,cy+400)).resize((420,420)),(420*j,0))
s.save('check_scale.jpg',quality=88);print(tiles)
