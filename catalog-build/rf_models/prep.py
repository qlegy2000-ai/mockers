import sys,json,os;sys.path.insert(0,'/home/user/mockers')
import numpy as np
from PIL import Image,ImageDraw
from recolor_blank import recolor,mask_white,cotton
S=os.path.dirname(os.path.abspath(__file__))
RC={'Black':'#262626','AegeanBlue':'#2c5060','Burgundy':'#6d2f43'}
def prep(k,ch_max=7,y_max=None):
    src=f'{S}/base/{k}.png'; a=np.array(Image.open(src).convert('RGB'));H,W=a.shape[:2]
    m0=mask_white(a,(W//2,int(H*0.45)),ch_max,y_max,2)[...,None]
    wt=m0*cotton(a.astype(float),0.025)+(1-m0)*a; Image.fromarray(wt.astype(np.uint8)).save(f'{S}/col/{k}_White.png')
    for c,h in RC.items(): recolor(src,h,f'{S}/col/{k}_{c}.png',None,ch_max,y_max,grow=2,texture=0.03)
    m=mask_white(a,(W//2,int(H*0.45)),ch_max,y_max)>0.5
    cx0=int(np.median(np.where(m[int(H*.45)])[0]))
    band=m[:,cx0-20:cx0+20].all(1); neck=int(np.argmax(band[int(H*.12):])+int(H*.12))
    ws=[]
    for y in range(neck+int(.30*H),neck+int(.36*H),5):
        xs=np.where(m[y])[0]
        if len(xs): ws.append((xs.max()-xs.min(),xs.min(),xs.max()))
    w,x0,x1=sorted(ws)[len(ws)//2]
    # centre = body centre below the sleeves; also report collar centre to check the pose is frontal
    cx=(x0+x1)//2
    L=json.load(open(f'{S}/landmarks.json')) if os.path.exists(f'{S}/landmarks.json') else {}
    L[k]=(neck,int(w),int(cx)); json.dump(L,open(f'{S}/landmarks.json','w'))
    return L[k],cx0
if __name__=='__main__':
    print(prep(sys.argv[1]))
