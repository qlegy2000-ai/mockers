# Measure each design's current hoodie/sweatshirt print (all linked on-sale colours) -> median ratios
import sys,json,statistics,os; sys.path.insert(0,'/home/user/mockers')
from measure_placement import landmarks,ratios,plausible
from PIL import Image
CC=json.load(open('/home/user/mockers/creatives/audit-dec17/keep/colour_check.json'))
TH='/home/user/mockers/creatives/audit-dec17/th'
aeg=['andy','anti-stalking','anxiety','breaking-sad','capitalism','comma-sutra','crocs','dear-music','devil-inside','disappointed-but-not-surprised','divers-evolution','eww-earth','get-a-helmet','humans','if-only','illegal','im-not-judgemantal','into-resting','italien','kill-bic','lies','mixed-up','moana-chicken','mommy-issues','my-therapist','national-psychotic','need-weed','the-nicest-asshole','c-o-d']
JOBS=[(d,'HD','Aegean Blue') for d in aeg]+[('illegal','HD','Iron Grey'),('comma-sutra','SW','Beetroot Purple')]
res={}
for d,l,c in JOBS:
    rs=[]
    for x in CC:
        if x['design']==d and x['line']==l and os.path.exists(f"{TH}/{x['media']}.jpg"):
            r=ratios(landmarks(Image.open(f"{TH}/{x['media']}.jpg")))
            if plausible(r): rs.append((x['colour'],round(r['w'],3),round(r['top'],3)))
    w=statistics.median([r[1] for r in rs]) if rs else None; t=statistics.median([r[2] for r in rs]) if rs else None
    res[f'{d}|{l}|{c}']=dict(w=w,top=t,n=len(rs),all=rs); print(d,l,c,w,t,len(rs))
json.dump(res,open('/home/user/mockers/creatives/colour-redo/hd_ratios.json','w'),indent=0)
