import sys, numpy as np, cv2
from PIL import Image
src, out, tgt = sys.argv[1], sys.argv[2], tuple(int(sys.argv[3][i:i+2],16) for i in (1,3,5))
x0,y0,x1,y1 = map(int, sys.argv[4].split(','))   # garment bbox
im = cv2.imread(src); h,w = im.shape[:2]
lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
b,g,r = [im[...,i].astype(int) for i in range(3)]
v = im.max(2)
m = np.zeros((h,w),np.uint8)
sel = (b >= r-2) & (v < 120)
m[y0:y1,x0:x1] = sel[y0:y1,x0:x1]
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5,5),np.uint8))
n,lbl,st,_ = cv2.connectedComponentsWithStats(m)
k = 1+np.argmax(st[1:,4]); m = (lbl==k).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25,25),np.uint8))
import os
if os.environ.get("MASK"): m=(cv2.imread(os.environ["MASK"],0)>0).astype(np.uint8)
cv2.imwrite(out.replace(".png","_mask.png"), m*255)
t = cv2.cvtColor(np.uint8([[tgt[::-1]]]), cv2.COLOR_BGR2LAB).astype(np.float32)[0,0]
L = lab[...,0]; med = np.median(L[m>0])
new = lab.copy()
new[...,0] = np.clip(L*(t[0]/med),0,255)
new[...,1] = t[1]; new[...,2] = t[2]
rgb = cv2.cvtColor(new.astype(np.uint8), cv2.COLOR_LAB2BGR)
a = cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]
res = (rgb*a + im*(1-a)).astype(np.uint8)
cv2.imwrite(out, res)
print('median before', np.median(im[m>0],0)[::-1], 'after', np.median(res[m>0],0)[::-1])
