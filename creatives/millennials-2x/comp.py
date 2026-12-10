import sys,json,os; sys.path.insert(0,'/home/user/mockers'); sys.path.insert(0,'.')
from PIL import Image
from print_realism import place
NC=json.load(open('/home/user/mockers/catalog-build/hoodie_sweat_neck_centres.json'))
def art(light):
    a=Image.open('artT/p051.png' if light else 'artT/p050.png').convert('RGBA')
    return a.crop(a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox())
R=float(sys.argv[1]) if len(sys.argv)>1 else 0.52
GEO={'regular':(469,390,506),'heavy':(482,425,503),'light':(455,397,503)}
os.makedirs('mil/out',exist_ok=True); done=[]
for f in sorted(os.listdir('pilot/blanks')):
    line,col=f[:-4].split('_'); neck,chest,cx=GEO[line]
    a=art(col in ('White','Pink')); w=round(R*chest); h=round(w*a.height/a.width)
    im=place(Image.open('pilot/blanks/'+f).convert('RGB'),a.resize((w,h),Image.LANCZOS),cx-w//2,round(neck+0.28*chest),tone=0.97,mute=0.04,shade=1.15,weave=0.35,soften=0.3,displace=0.8)
    o=f'mil/out/{line}_{col}.jpg'; im.save(o,quality=93); done.append(o)
for g,cols,W,TOP in [('hd',['AegeanBlue','Black','IronGrey','Purple'],300,520),('sw',['BeetrootPurple','Black','DarkBlue','DarkGreen'],720,1100)]:
    for c in cols:
        b=Image.open(f'models_clean/{g}_{c}.png').convert('RGBA'); base=Image.new('RGB',b.size,'white'); base.paste(b,mask=b.split()[-1])
        cx=NC[('Hoodie|' if g=='hd' else 'Sweatshirt|')+c]; a=art(False); h=round(W*a.height/a.width)
        im=place(base,a.resize((W,h),Image.LANCZOS),cx-W//2,TOP,tone=0.98,mute=0.03,shade=1.1,weave=0.35,soften=0.3,displace=0.8)
        o=f'mil/out/{"hoodie" if g=="hd" else "sweatshirt"}_{c}.jpg'; im.save(o,quality=93); done.append(o)
th=[]
for o in done:
    i=Image.open(o); i.thumbnail((360,480)); th.append((i,os.path.basename(o)))
from PIL import ImageDraw
s=Image.new('RGB',(360*8,500*((len(th)+7)//8)),'white'); d=ImageDraw.Draw(s)
for k,(i,n) in enumerate(th): x,y=(k%8)*360,(k//8)*500; s.paste(i,(x,y+18)); d.text((x+4,y+2),n,fill='black')
s.save('mil/preview.jpg',quality=88); print(len(done))
