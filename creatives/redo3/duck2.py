from PIL import Image;import numpy as np
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/'
d=Image.open(S+'artfull/p18.png').convert('RGBA');d=d.crop(d.getbbox());a=np.array(d).astype(float)
h,w=a.shape[:2];R=w/2;yy,xx=np.mgrid[:h,:w];dx=xx-w/2;dy=yy-h/2;r=np.hypot(dx,dy)/R
lum=a[...,:3]@[.3,.59,.11];dark=(lum<110)&(a[...,3]>0)&(a[...,2]>a[...,0])  # navy = blue>red
band=(r>0.6)&(r<0.93)&(np.abs(dy)>0.28*R)
m=dark&band;print('text px',m.sum())
t=np.clip((110-lum)/60,0,1)  # keep antialias
for c in range(3): a[...,c]=np.where(m,a[...,c]*(1-t)+250*t,a[...,c])
d=Image.fromarray(a.astype('uint8'),'RGBA')
bg=Image.open('duck.png');n=Image.new('RGBA',d.size,(0,0,0,0))
from PIL import ImageDraw;ImageDraw.Draw(n).ellipse((6,6,w-6,h-6),fill=(16,32,55,255));n.alpha_composite(d);n.save('duck.png')
g=Image.new('RGB',(450,450),(120,120,120));n.thumbnail((420,420));g.paste(n,(15,15),n);g.save('duck_check.jpg')
