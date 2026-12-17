import json,sys,os
from PIL import Image,ImageDraw
sys.path.insert(0,'/home/user/mockers/creatives/audit-dec17')
CC=json.load(open('/home/user/mockers/creatives/audit-dec17/keep/colour_check.json'))
TH='/home/user/mockers/creatives/audit-dec17/th'
J=json.load(open(sys.argv[1])); out=sys.argv[2]
def old(d,l,c):
    for x in CC:
        if x['design']==d and x['line']==l and x['colour']==c: return f"{TH}/{x['media']}.jpg"
W,H=200,300; n=4; tiles=[]
for d,l,c,fn,*_ in J:
    t=Image.new('RGB',(2*W+10,H+24),'white'); o=old(d,l,c)
    for i,f in enumerate([o,f'new/{fn}']):
        if f and os.path.exists(f):
            im=Image.open(f).convert('RGB'); im.thumbnail((W,H)); t.paste(im,(i*(W+10)+(W-im.width)//2,24))
    ImageDraw.Draw(t).text((4,4),f'{d[:26]} {l} {c}  old | new',fill='black'); tiles.append(t)
s=Image.new('RGB',(n*(2*W+20),((len(tiles)+n-1)//n)*(H+34)),'#ddd')
for i,t in enumerate(tiles): s.paste(t,((i%n)*(2*W+20),(i//n)*(H+34)))
s.save(out,quality=85); print(out,len(tiles))
