# Colour redo batch 2: hoodie Aegean / Iron Grey + sweatshirt Beetroot on models_clean site blanks.
# Width: measured from the design's current photos when plausible (hd_ratios.json, x landmark chest), else
# min(0.33, tee size x1.3 x0.72) x garment width. Top: site standard (hd neck+0.15 gw = 520, sw 0.24 gw = 1100).
import sys,json,os; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
from tee_art import art
from tee_build import size
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/'
OUT='/home/user/mockers/creatives/colour-redo/new'
R=json.load(open('/home/user/mockers/creatives/colour-redo/hd_ratios.json'))
NC=json.load(open('/home/user/mockers/catalog-build/hoodie_sweat_neck_centres.json'))
G={'HD':('hd','Hoodie',230/0.36,520,592,'hoodie'),'SW':('sw','Sweatshirt',490/0.36,1100,1169,'sweatshirt')}
done=[]
for k,v in R.items():
    d,l,col=k.split('|'); g,nm,gw,top,lchest,suf=G[l]; c=col.replace(' ','')
    f=art(d,False); a=Image.open(f).convert('RGBA'); a=a.crop(a.split()[-1].point(lambda q:255 if q>20 else 0).getbbox())
    W=round(v['w']*lchest) if v['w'] else round(min(0.33,size(f)*1.3*0.72)*gw); W=min(W,round(0.38*gw)); h=round(W*a.height/a.width)
    if l=='HD' and c=='AegeanBlue': top=482; c2='AegeanBlue_tee'  # owner 17 Dec: tee shade, print between 445 and 520
    else: c2=c
    b=Image.open(f'{S}models_clean/{g}_{c2}.png').convert('RGBA'); base=Image.new('RGB',b.size,'white'); base.paste(b,mask=b.split()[-1])
    im=place(base,a.resize((W,h),Image.LANCZOS),NC[f'{nm}|{c}']-W//2,top,tone=0.98,mute=0.03,shade=1.1,weave=0.35,soften=0.3,displace=0.8)
    fn=f'{d}-{suf}__{c}.jpg'; im.save(f'{OUT}/{fn}',quality=93); done.append([d,l,col,fn,f]); print(fn,W,round(W/gw,3),'measured' if v['w'] else 'std')
json.dump(done,open('/home/user/mockers/creatives/colour-redo/hd_jobs.json','w'),indent=0)
