import sys,json,os; sys.path.insert(0,'/home/user/mockers'); sys.path.insert(0,'.')
from PIL import Image, ImageDraw
from print_realism import place
NC=json.load(open('/home/user/mockers/catalog-build/hoodie_sweat_neck_centres.json'))
def art():
    a=Image.open('artT/p050.png').convert('RGBA')
    return a.crop(a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox())
HW,HT,SW,ST=[int(x) for x in sys.argv[1:5]]
done=[]
for g,cols,W,TOP in [('hd',['AegeanBlue','Black','IronGrey','Purple'],HW,HT),('sw',['BeetrootPurple','Black','DarkBlue','DarkGreen'],SW,ST)]:
    for c in cols:
        b=Image.open(f'models_clean/{g}_{c}.png').convert('RGBA'); base=Image.new('RGB',b.size,'white'); base.paste(b,mask=b.split()[-1])
        cx=NC[('Hoodie|' if g=='hd' else 'Sweatshirt|')+c]; a=art(); h=round(W*a.height/a.width)
        im=place(base,a.resize((W,h),Image.LANCZOS),cx-W//2,TOP,tone=0.98,mute=0.03,shade=1.1,weave=0.35,soften=0.3,displace=0.8)
        o=f'mil/out/{"hoodie" if g=="hd" else "sweatshirt"}_{c}.jpg'; im.save(o,quality=93); done.append(o)
# check sheet: each garment scaled so garment width (arms incl.) is equal: hoodie 639px, sweat 1360, tee 615
scale={'hoodie':615/639,'sweatshirt':615/1360}
tiles=[]
for o in ['mil/out/regular_Black.jpg','mil/out/heavy_Black.jpg']+done:
    i=Image.open(o); n=os.path.basename(o).split('_')[0]; k=scale.get(n,1.0)
    i=i.resize((round(i.width*k),round(i.height*k)))
    tiles.append(i)
# crop each to 800x800 around centre-top torso
s=Image.new('RGB',(5*420,2*440),'white');d=ImageDraw.Draw(s)
for j,i in enumerate(tiles):
    cx=i.width//2; cy=int(i.height*0.45)
    c=i.crop((cx-400,cy-400,cx+400,cy+400)).resize((420,420))
    s.paste(c,((j%5)*420,(j//5)*440))
s.save('mil/winter_check.jpg',quality=88)
