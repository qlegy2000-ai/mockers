# Colour redo batch 1 (tees): correct-colour clean blanks + real artwork, 9 Dec pilot method.
# run from scratchpad (tee_art uses relative art26/ artT/ paths): python3 /home/user/mockers/creatives/colour-redo/tees.py
import sys,json,os; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
from tee_art import art
from tee_build import size
OUT='/home/user/mockers/creatives/colour-redo/new'; os.makedirs(OUT,exist_ok=True)
GEO={'regular':(469,390,506),'heavy':(482,425,503),'light':(455,397,503),'light_Pink':(449,397,503)}
LINE={'HV':('heavy','oversized-heavy-premium-tshirt'),'LS':('light','oversized-light-soft-tshirt'),'RF':('regular','regular-fit-t-shirt')}
BIG={'mommy-issues':1.25}
POST={'divers-evolution':1.2,'c-o-d':1.2}   # owner 17 Dec: 20% bigger than the standard size
beet=['breaking-sad','capitalism','comma-sutra','need-weed','wish-you-were-beer','word-filter','trust-the-process']
wht=['andy-the-office','divers-evolution','eww-earth','hope','im-not-judgemantal','kill-bic','mixed-up','mommy-issues','italien','reality-called','rock-paper-liquor','stranger-shit','uncle-wes','wish-you-were-beer']
import sys as _s
COD=[('c-o-d','HV',c) for c in ('White','Black','Burgundy','Beetroot Purple')]+[('c-o-d','LS',c) for c in ('White','Black','Burgundy','Pink','Aegean Blue')]+[('c-o-d','RF',c) for c in ('White','Black','Burgundy','Aegean Blue')]
ODD=[('devil-inside','HV',c) for c in ('Black','Burgundy','White')]+[('devil-inside','LS',c) for c in ('Black','Burgundy','White','Pink')]+[('led-zep','HV','White'),('led-zep','LS','White')]+[(d,l,'Burgundy') for d in ('humans','lies','national-psychotic','paranoid','reality-called','stranger-shit') for l in ('HV','LS')]
JOBS=ODD if 'odd' in _s.argv else COD+[('divers-evolution','HV','White'),('divers-evolution','LS','White')] if 'cod' in _s.argv else [('lies','LS','Aegean Blue'),('lies','HV','Beetroot Purple'),('lies','RF','Black'),('lies','RF','Aegean Blue')] if 'lies' in _s.argv else [(d,'HV','Beetroot Purple') for d in beet]+[(d,l,'White') for d in wht for l in ('HV','LS')]+[('must-be-ai','RF','Burgundy'),('comma-sutra','LS','Pink'),('fail','LS','Pink'),('grumpy-owl','LS','Pink')]
done=[]
for d,l,col in JOBS:
    line,suf=LINE[l]; c=col.replace(' ',''); light=col in ('White','Pink')
    f=art(d,light); a=Image.open(f).convert('RGBA'); a=a.crop(a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox())
    neck,chest,cx=GEO.get(f'{line}_{c}',GEO[line]); w=round(min(0.45,size(f)*1.3*BIG.get(d,1))*POST.get(d,1)*chest); h=round(w*a.height/a.width)
    base=Image.open(f'pilot/blanks/{line}_{c}.png').convert('RGB')
    im=place(base,a.resize((w,h),Image.LANCZOS),cx-w//2,round(neck+0.30*chest),tone=0.97,mute=0.04,shade=1.15,weave=0.35,soften=0.3,displace=0.8)
    fn=f'{d}-{suf}__{c}.jpg'; im.save(f'{OUT}/{fn}',quality=93); done.append([d,l,col,fn,f]); print(fn,w)
json.dump(done,open('/home/user/mockers/creatives/colour-redo/'+('odd_jobs.json' if 'odd' in _s.argv else 'cod_jobs.json' if 'cod' in _s.argv else 'lies_jobs.json' if 'lies' in _s.argv else 'tees_jobs.json'),'w'),indent=0)
