import json,concurrent.futures as cf
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
o=[x for x in json.load(open('audit/all_media.json')) if not x['ours'] and x['url']]
def sm(x):
    f=f"audit/img/{x['mid'].split('/')[-1]}.jpg"
    try: L=np.asarray(Image.open(f).convert('L')).astype(float)
    except Exception: return None
    H,W=L.shape;b=max(6,int(min(H,W)*0.10))
    m=ndi.uniform_filter(L,7);s=np.sqrt(np.maximum(ndi.uniform_filter(L*L,7)-m*m,0))
    strip=np.concatenate([s[:b,:].ravel(),s[:, :b].ravel(),s[:, -b:].ravel()])   # top + sides (bottom often legs/floor)
    return (x['mid'],float((strip<4).mean()))
with cf.ThreadPoolExecutor(8) as ex: r=dict(filter(None,ex.map(sm,o)))
json.dump(r,open('audit/smooth.json','w'))
import numpy as np;v=np.array(list(r.values()));print(np.percentile(v,[10,25,50,75,90]).round(2))
