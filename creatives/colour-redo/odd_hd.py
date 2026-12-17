# LED ZEP hoodie Offwhite (old photo print far too big): standard size min(0.33, tee size x1.3 x0.72) x gw, top 520, models_clean.
import sys,json; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
from tee_art import art
from tee_build import size
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/'
NC=json.load(open('/home/user/mockers/catalog-build/hoodie_sweat_neck_centres.json'))
gw=230/0.36; d='led-zep'; f=art(d,True)
a=Image.open(f).convert('RGBA'); a=a.crop(a.split()[-1].point(lambda q:255 if q>20 else 0).getbbox())
W=round(min(0.33,size(f)*1.3*0.72)*gw); h=round(W*a.height/a.width)
b=Image.open(f'{S}models_clean/hd_Offwhite.png').convert('RGBA'); base=Image.new('RGB',b.size,'white'); base.paste(b,mask=b.split()[-1])
im=place(base,a.resize((W,h),Image.LANCZOS),NC['Hoodie|Offwhite']-W//2,520,tone=0.98,mute=0.03,shade=1.1,weave=0.35,soften=0.3,displace=0.8)
fn='led-zep-hoodie__Offwhite.jpg'; im.save('/home/user/mockers/creatives/colour-redo/new/'+fn,quality=93); print(fn,W)
json.dump([[d,'HD','Offwhite',fn,f]],open('/home/user/mockers/creatives/colour-redo/odd_hd_jobs.json','w'))
