# SORRY PRINCESS + STONED = BACK prints (owner 17 Dec). Uses the MBF back blanks (scratch s26/mbf_blanks, same people as MBF):
# heavy p30 Black/p31 White/p32 DkGreen/p33 Burgundy/p34 Beetroot (collar 355, torso 445, cx 478), light p35 Black/p37 White/p38 Burgundy/
# p39 Aegean (418/430/478), sweat p36 Black/p40 Offwhite/p41 DkGreen/p42 DkBlue/p43 Beetroot (372/445/477).
# Size: width = min(Wf x torso, Hmax x torso x art aspect), top = collar + 0.30 x torso (FRIENDLY back ratio, owner approved).
# Run from scratchpad (tee_art paths).
import sys,json; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
from tee_art import art
B='s26/mbf_blanks/'; OUT='/home/user/mockers/creatives/colour-redo/new/'
G={'HV':(355,445,478,'oversized-heavy-premium-tshirt'),'LS':(418,430,478,'oversized-light-soft-tshirt'),'SW':(372,445,477,'sweatshirt'),'RF':(389,430,512,'regular-fit-t-shirt')}   # RF = Canva back-view man (MAHd__LzqNU black), scratch rfback/<Colour>.png 1024x1536
P={('HV','White'):31,('HV','Beetroot Purple'):34,('LS','White'):37,('LS','Aegean Blue'):39,('SW','Offwhite'):40,('LS','Pink'):44}
MULT={('led-zep','HV'):1.15,('led-zep','LS'):1.15}   # owner 17 Dec: LED ZEP tees 15% bigger
TOPF={('stoned','SW'):0.225}   # owner 17 Dec: STONED sweatshirt between 0.30 and 0.15
SIZE={'sorry-princess':(0.50,0.78),'stoned':(0.58,0.60),'led-zep':(0.55,0.62)}   # (width frac, max height frac) of torso
JOBS=[('sorry-princess','HV','Beetroot Purple'),('sorry-princess','RF','Black'),('sorry-princess','RF','White'),('sorry-princess','RF','Burgundy'),('sorry-princess','RF','Aegean Blue'),('stoned','RF','White'),('sorry-princess','LS','Aegean Blue'),('stoned','HV','White'),('stoned','LS','White'),('stoned','SW','Offwhite'),('led-zep','HV','White'),('led-zep','LS','White'),('led-zep','LS','Pink'),('led-zep','SW','Offwhite')]   # LED ZEP = back print (owner 17 Dec)
done=[]
ONLY=sys.argv[1:]
for d,l,col in JOBS:
    if ONLY and f'{d}:{l}' not in ONLY and f'{d}:{l}:{col}' not in ONLY: continue
    collar,tor,cx,suf=G[l]; light=col in ('White','Offwhite','Pink')
    f=art(d,light); a=Image.open(f).convert('RGBA'); a=a.crop(a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox())
    wf,hf=SIZE[d]; W=round(min(wf*tor, hf*tor*a.width/a.height)); W=round(W*MULT.get((d,l),1)); H=round(W*a.height/a.width)
    base=Image.open(f"rfback/{col.replace(' ','')}.png" if l=='RF' else f'{B}p{P[(l,col)]}.png').convert('RGB')
    im=place(base,a.resize((W,H),Image.LANCZOS),cx-W//2,round(collar+TOPF.get((d,l),0.30)*tor),tone=0.97,mute=0.04,shade=1.15,weave=0.35,soften=0.3,displace=0.8)
    fn=f"{d}-{suf}__{col.replace(' ','')}.jpg"; im.save(OUT+fn,quality=93); done.append([d,l,col,fn,f]); print(fn,W,H,base.size)
J='/home/user/mockers/creatives/colour-redo/backs_jobs.json'
import os
old=json.load(open(J)) if os.path.exists(J) else []
keep=[o for o in old if o[3] not in {x[3] for x in done}]
json.dump(keep+done,open(J,'w'))
