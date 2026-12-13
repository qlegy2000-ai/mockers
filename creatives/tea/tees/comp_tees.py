"""PEOPLE IN A BAG tees: black ink on White, butter yellow on darks. print W = WR x chest, top neck + 0.30 x chest."""
import sys,os,json; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad'
GEO={'regular':(469,390,506),'heavy':(482,425,503),'light':(455,397,503)}
LINE={'heavy':'oversized-heavy-premium-tshirt','light':'oversized-light-soft-tshirt','regular':'regular-fit-t-shirt'}
COLS={'regular':['White','Black','AegeanBlue','Burgundy'],'heavy':['White','Black','Burgundy','BeetrootPurple'],'light':['White','Black','Burgundy','AegeanBlue']}
WR=float(sys.argv[1]) if len(sys.argv)>1 else 0.38
ART='/home/user/mockers/creatives/tea/art/'
blk=Image.open(ART+'art_black.png').convert('RGBA'); but=Image.open(ART+'art_butter.png').convert('RGBA')
os.makedirs('out',exist_ok=True); man=[]
for line,cols in COLS.items():
    for col in cols:
        a=blk if col=='White' else but
        neck,chest,cx=GEO[line]; w=round(WR*chest); h=round(w*a.height/a.width)
        light=col=='White'
        im=place(Image.open(f'{S}/pilot/blanks/{line}_{col}.png').convert('RGB'),a.resize((w,h),Image.LANCZOS),cx-w//2,round(neck+0.30*chest),
                 tone=0.99,mute=0.0,shade=0.7 if light else 1.1,opacity=0.97,weave=0.3,soften=0.3,displace=0.8)
        f=f'out/people-in-a-bag-{LINE[line]}__{col}.jpg'; im.save(f,quality=93); man.append([line,col,[os.path.basename(f)],'ok']); print(f,w,h)
json.dump(man,open('out/mockups.json','w'),indent=1)
ims=[Image.open('out/'+m[2][0]) for m in man]
T=[i.resize((341,512)) for i in ims]; sh=Image.new('RGB',(341*4,512*3),'white')
for k,t in enumerate(T): sh.paste(t,((k%4)*341,(k//4)*512))
sh.save('sheet_tees.jpg',quality=88)
z=[Image.open('out/'+m[2][0]).crop((330,480,690,840)) for m in man[:4]]
zs=Image.new('RGB',(360*4,360)); [zs.paste(t,(360*i,0)) for i,t in enumerate(z)]; zs.save('zoom_tees.jpg',quality=90)
