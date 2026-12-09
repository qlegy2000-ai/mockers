import sys,numpy as np; sys.path.insert(0,'/home/user/mockers')
from PIL import Image, ImageDraw
from print_realism import place
def crop_art(p):
    a=Image.open(p).convert('RGBA'); return a.crop(a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox())
blk=crop_art('s26/mbf_black.png'); lime=crop_art('s26/mbf_lime.png')
# old sizes/tops (owner: right size on hoodies); new cx = body centre at print height
OLD={'Black':(141,487),'Offwhite':(145,485),'Purple':(160,496),'IronGrey':(150,507),'AegeanBlue':(158,497)}
out=[]
for c,(w,top) in OLD.items():
    b=Image.open(f'models_clean/hd_{c}.png').convert('RGBA'); al=np.array(b)[...,3]>128
    mids=[]
    for y in range(top, top+150, 10):
        xs=np.where(al[y])[0]; mids.append((xs.min()+xs.max())/2)
    cx=round(np.median(mids))
    base=Image.new('RGB',b.size,'white'); base.paste(b,mask=b.split()[-1])
    art=blk if c=='Offwhite' else lime
    h=round(w*art.height/art.width)
    im=place(base,art.resize((w,h),Image.LANCZOS),cx-w//2,top,tone=0.98,mute=0.03,shade=1.1,weave=0.35,soften=0.3,displace=0.8)
    im.save(f'mbf_front/Hoodie_{c}.jpg',quality=93); print(c,'cx',cx,'w',w,'top',top)
    g=im.copy(); d=ImageDraw.Draw(g); d.line([(cx,0),(cx,1096)],fill=(0,200,255),width=2); out.append(g.crop((cx-330,150,cx+330,1000)))
s=Image.new('RGB',(5*400,515),'white')
for k,g in enumerate(out): s.paste(g.resize((400,515)),(k*400,0))
s.save('mbf_front/hood_check.jpg',quality=85)
