from PIL import Image,ImageDraw;import numpy as np
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/'
# Middle fingers
a=Image.open(S+'artT/p049.png').convert('RGBA');a.crop(a.getbbox()).save('mf.png')
# Duck: navy disc behind badge (matches cover)
d=Image.open(S+'artfull/p18.png').convert('RGBA');d=d.crop(d.getbbox())
cv=np.array(Image.open('/home/user/mockers/creatives/redo3/current/ad_hd.jpg').convert('RGB'))[8,8];print('navy',cv)
w,h=d.size;r=min(w,h)/2;bg=Image.new('RGBA',d.size,(0,0,0,0))
ImageDraw.Draw(bg).ellipse((w/2-r+6,h/2-r+6,w/2+r-6,h/2+r-6),fill=tuple(int(x) for x in cv)+(255,))
bg.alpha_composite(d);bg.save('duck.png');print('duck',d.size)
# Boobs: key the #161617 square
b=np.array(Image.open(S+'newart/p0001.png').convert('RGB')).astype(float)
sq=(np.abs(b-[22,22,23]).max(2)<4);ys,xs=np.where(sq);b=b[ys.min():ys.max()+1,xs.min():xs.max()+1]
dist=np.abs(b-[22,22,23]).max(2);al=np.clip((dist-4)/8,0,1)*255
o=Image.fromarray(np.dstack([b,al]).astype('uint8'),'RGBA');o=o.crop(o.getbbox());o.save('boobs.png');print('boobs',o.size)
g=Image.new('RGB',(1200,500),(120,120,120))
for i,f in enumerate(['mf.png','duck.png','boobs.png']):
  t=Image.open(f);t.thumbnail((380,380));g.paste(t,(i*400,40),t)
g.save('art_check.jpg')
