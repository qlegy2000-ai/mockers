import json,sys,os,concurrent.futures as cf;sys.path.insert(0,'/home/user/mockers')
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from measure_placement import landmarks,ratios
o=[x for x in json.load(open('audit/all_media.json')) if not x['ours'] and x['url']]
def feat(x):
    f=f"audit/img/{x['mid'].split('/')[-1]}.jpg"
    try: im=Image.open(f).convert('RGB')
    except Exception: return None
    a=np.asarray(im).astype(float);H,W=a.shape[:2];L=a.mean(-1)
    b=max(4,int(min(H,W)*0.06))
    border=np.concatenate([a[:b].reshape(-1,3),a[-b:].reshape(-1,3),a[:,:b].reshape(-1,3),a[:,-b:].reshape(-1,3)])
    bstd=float(border.std(0).mean())
    gx=ndi.sobel(L,1);gy=ndi.sobel(L,0);g=np.hypot(gx,gy)
    edge_border=float(np.concatenate([g[:b].ravel(),g[:,:b].ravel(),g[:,-b:].ravel()]).mean())
    r=None
    try: r=ratios(landmarks(im))
    except Exception: pass
    return dict(mid=x['mid'],bstd=bstd,eborder=edge_border,ratio=r)
with cf.ThreadPoolExecutor(8) as ex: res=[r for r in ex.map(feat,o) if r]
json.dump(res,open('audit/feat.json','w'))
print(len(res))
