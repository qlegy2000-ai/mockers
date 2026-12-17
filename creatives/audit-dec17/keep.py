# Builds keep-set sheets: cover + the image linked to each on-sale colour, per design; plus colour-distance check.
import json,os,re
from PIL import Image,ImageDraw,ImageFont
import numpy as np
D=os.path.dirname(os.path.abspath(__file__))
P=json.load(open(f'{D}/products.json'))
EXP={'Black':(25,25,25),'White':(235,235,235),'Offwhite':(225,220,205),'Purple':(70,40,85),'Aegean Blue':(15,60,85),
 'Iron Grey':(95,95,100),'Dark Green':(35,55,45),'Dark Blue':(30,35,60),'Beetroot Purple':(55,15,35),'Burgundy':(100,25,35),'Pink':(245,180,190)}
LINES=[('Hoodie','HD'),('Sweatshirt','SW'),('Oversized Heavy Premium','HV'),('Oversized Light-Soft','LS'),('Regular Fit T-Shirt','RF')]
SUF=['-hoodie','-sweatshirt','-oversized-heavy-premium-tshirt','-oversized-light-soft-tshirt','-regular-fit-t-shirt']
def design(h):
    for s in SUF:
        if h.endswith(s): return h[:-len(s)]
    return h
by={}
for p in P: by.setdefault(design(p['handle']),{})[p['productType']]=p
def mid(g): return g.split('/')[-1]
def th(m):
    f=f'{D}/th/{mid(m)}.jpg'
    return Image.open(f).convert('RGB') if os.path.exists(f) else None
def col(im):
    a=np.asarray(im.resize((100,140))).astype(int)
    box=a[70:120,30:70].reshape(-1,3)
    return tuple(int(x) for x in np.median(box,0))
TW,TH=110,150
font=ImageFont.load_default()
rows=[];flags=[]
for dname in sorted(by):
    for t,ab in LINES:
        p=by[dname].get(t)
        if not p: continue
        media=[x['id'] for x in p['media']['nodes']]
        cells=[('cover',media[0] if media else None)]
        for c,v in p['colours'].items():
            if v['sale']: cells.append((c,v['media'][0] if v['media'] else None))
        for c,m in cells[1:]:
            if m and th(m) is not None:
                rgb=col(th(m)); e=EXP.get(c)
                if e:
                    dd=sum((a-b)**2 for a,b in zip(rgb,e))**.5
                    # nearest expected colour
                    near=min(EXP,key=lambda k:sum((a-b)**2 for a,b in zip(rgb,EXP[k])))
                    flags.append(dict(design=dname,line=ab,colour=c,media=mid(m),rgb=rgb,dist=round(dd),nearest=near,handle=p['handle']))
        rows.append((dname,ab,cells))
json.dump(flags,open(f'{D}/keep/colour_check.json','w'),indent=0)
# sheets: 12 rows per page, up to 8 cells per row
PER=12;W=60+8*TW
for k in range(0,len(rows),PER):
    chunk=rows[k:k+PER];S=Image.new('RGB',(W,len(chunk)*(TH+14)),'white');dr=ImageDraw.Draw(S)
    for r,(dn,ab,cells) in enumerate(chunk):
        y=r*(TH+14);dr.text((2,y+2),f'{dn[:9]}\n{ab}',fill='black',font=font)
        for j,(c,m) in enumerate(cells[:8]):
            x=60+j*TW;im=th(m) if m else None
            if im is None: dr.rectangle([x,y,x+TW-4,y+TH],outline='red',width=3);dr.text((x+5,y+60),'NO IMAGE',fill='red',font=font)
            else:
                im.thumbnail((TW-4,TH));S.paste(im,(x,y))
            dr.text((x,y+TH+1),c[:16],fill='black',font=font)
    S.save(f'{D}/keep/k{k//PER:03d}.jpg',quality=80)
print(len(rows),'rows',len(flags),'colour checks')
