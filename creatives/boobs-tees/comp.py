import sys,os,json; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad'
GEO={'regular':(469,390,506),'heavy':(482,425,503),'light':(455,397,503)}
LINE={'heavy':'oversized-heavy-premium-tshirt','light':'oversized-light-soft-tshirt','regular':'regular-fit-t-shirt'}
COLS={'heavy':['Black','Burgundy','BeetrootPurple'],'light':['Black','Burgundy','AegeanBlue'],'regular':['Black','Burgundy','AegeanBlue']}
WR=float(sys.argv[1]) if len(sys.argv)>1 else 0.29
a=Image.open('/home/user/mockers/creatives/redo3/art_boobs.png').convert('RGBA'); import numpy as np; A=np.array(a); A[...,3][A[...,3]<60]=0; a=Image.fromarray(A); a=a.crop(a.split()[-1].point(lambda v:255 if v>128 else 0).getbbox())
man=[]
for line,cols in COLS.items():
    for col in cols:
        neck,chest,cx=GEO[line]; w=round(WR*chest); h=round(w*a.height/a.width)
        im=place(Image.open(f'{S}/pilot/blanks/{line}_{col}.png').convert('RGB'),a.resize((w,h),Image.LANCZOS),cx-w//2,round(neck+0.30*chest),tone=0.97,mute=0.04,shade=1.15,weave=0.35,soften=0.3,displace=0.8)
        f=f'{S}/boobs/out/booooobs-{LINE[line]}__{col}.jpg'; im.save(f,quality=93); man.append([line,col,[f],'ok']); print(os.path.basename(f),w,h)
json.dump(man,open(f'{S}/boobs/out/mockups.json','w'),indent=1)
# sheet: 9 tees + hoodie ref
ims=[Image.open(m[2][0]) for m in man]+[Image.open('/home/user/mockers/creatives/redo3/new/booooobs-hoodie__Black__A.jpg')]
T=[i.resize((341,512)) for i in ims]; sh=Image.new('RGB',(341*5,512*2),'white')
for k,t in enumerate(T): sh.paste(t,((k%5)*341,(k//5)*512))
sh.save(f'{S}/boobs/sheet.jpg',quality=88)
z=[Image.open(m[2][0]).crop((300,420,710,830)) for m in man[::3]]
zs=Image.new('RGB',(410*3,410)); [zs.paste(t,(410*i,0)) for i,t in enumerate(z)]; zs.save(f'{S}/boobs/zoom.jpg',quality=90)
