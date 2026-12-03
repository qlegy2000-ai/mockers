import sys,json,os,io,urllib.request;sys.path.insert(0,'.');sys.path.insert(0,'/home/user/mockers')
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from compose_v2 import LANDMARKS,FILES
from print_realism import place
from tee_art import art as art_for, MAP
NC=json.load(open('pu/neck_centres.json'))
FIX={('Hoodie',c) for c in ['Black','Offwhite','IronGrey','Purple']}|{('Sweatshirt',c) for c in ['BeetrootPurple','Black','DarkGreen','Offwhite']}
SPECIAL={'american-idiot':None,'same-shit-different-year':None,'nice-try-china':None,'booooobs':None}
def rgb(p):
    im=Image.open(p)
    if im.mode=='RGBA': b=Image.new('RGB',im.size,'white');b.paste(im,mask=im.split()[-1]);return b
    return im.convert('RGB')
mine=json.load(open('mine_hs.json'));res=[]
for x in mine:
    st,c,d=x['style'],x['col'],x['design']
    if (st,c) not in FIX: continue
    key=f"{d}_{st}_{c}"
    EXTRA={'american-idiot':('new3/p0010.png','new3/p0010.png'),'same-shit':('new3/p0012.png','new3/p0011.png'),'nice-try-china':('newart/p0001.png','newart/p0001.png'),'booooobs':('newart/p0007.png','newart/p0007.png')}
    if d not in MAP and d not in EXTRA: res.append((key,'SKIP no art map'));continue
    if os.path.exists(f'recentre/new/{key}.jpg'): res.append((key,'OK done',x['pid'],x['mid'],x['handle'],c));continue
    url=[u for u in [None]]
    # download live image
    if not os.path.exists(f'recentre/old/{key}.jpg'):
        q=json.load(urllib.request.urlopen(f'https://mockers.shop/products/{x["handle"]}.js'))
        src=[i for i in q['images'] if key in i or x['fn'].split('.')[0] in i]
        if not src: res.append((key,'SKIP not found'));continue
        u=src[0]; u='https:'+u if u.startswith('//') else u
        open(f'recentre/old/{key}.jpg','wb').write(urllib.request.urlopen(u).read())
    old=np.asarray(Image.open(f'recentre/old/{key}.jpg').convert('RGB')).astype(float)
    bimg=rgb(f'models/{FILES[st].format(c)}'); k=old.shape[1]/bimg.width
    if abs(old.shape[0]/bimg.height-k)>0.01: res.append((key,'SKIP size'));continue
    if k!=1: bimg=bimg.resize((old.shape[1],old.shape[0]),Image.LANCZOS)
    base=np.asarray(bimg).astype(float)
    n,cw,cx=[v*k for v in LANDMARKS[(st,c)]]
    diff=np.abs(old-base).max(-1)>40
    diff[:int(n-0.1*cw)]=False; diff[int(n+1.2*cw):]=False
    diff[:, :int(cx-0.6*cw)]=False; diff[:, int(cx+0.6*cw):]=False
    diff=ndi.binary_opening(diff,iterations=1)
    ys,xs=np.where(diff)
    if len(xs)<200: res.append((key,'SKIP no print found'));continue
    x0,x1,y0,y1=np.percentile(xs,0.2),np.percentile(xs,99.8),np.percentile(ys,0.2),np.percentile(ys,99.8)
    ap=(EXTRA[d][1] if c=='Offwhite' else EXTRA[d][0]) if d in EXTRA else art_for(d,c=='Offwhite')
    a=Image.open(ap).convert('RGBA');a=a.crop(a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox())
    asp_old=(y1-y0)/max(1,(x1-x0)); asp_art=a.height/a.width
    if abs(asp_old/asp_art-1)>0.15: res.append((key,f'SKIP art mismatch {asp_old:.2f} vs {asp_art:.2f}'));continue
    pw=max(x1-x0,(y1-y0)/asp_art); ph=a.height*pw/a.width; ycen=(y0+y1)/2; y0=ycen-ph/2; a=a.resize((round(pw),round(ph)),Image.LANCZOS)
    clean=f'models/{FILES[st].format(c)}' if (st,c)==('Sweatshirt','Offwhite') else f'models_clean/{FILES[st].format(c)}'
    newx=NC[f'{st}|{c}']*k
    cb=rgb(clean)
    if k!=1: cb=cb.resize((old.shape[1],old.shape[0]),Image.LANCZOS)
    place(cb,a,round(newx-pw/2),round(y0),tone=0.98,mute=0.03,shade=1.1,weave=0.5).save(f'recentre/new/{key}.jpg',quality=93)
    res.append((key,f'OK shift {newx-(x0+x1)/2:+.0f}px',x['pid'],x['mid'],x['handle'],c))
json.dump(res,open('recentre/report.json','w'),indent=0)
from collections import Counter
print(Counter(r[1].split(' ')[0]+' '+(r[1].split(' ')[1] if r[1].startswith('SKIP') else '') for r in res))
for r in res:
    if r[1].startswith('SKIP'): print(r)
