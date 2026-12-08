# make white/near-white background transparent by flood fill from border
import sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
src,dst,tol=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 30
im=Image.open(src).convert('RGB'); w,h=im.size
a=np.asarray(im).astype(int)
white=(a.min(axis=2)>255-tol)
mask=Image.fromarray((white*255).astype('uint8'))
# flood fill connected white region from corners
seed=Image.new('L',(w,h),0)
m=mask.copy()
for xy in [(0,0),(w-1,0),(0,h-1),(w-1,h-1),(w//2,0),(w//2,h-1),(0,h//2),(w-1,h//2)]:
    if m.getpixel(xy)==255: ImageDraw.floodfill(m,xy,128)
bg=(np.asarray(m)==128)
alpha=np.where(bg,0,255).astype('uint8')
al=Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(0.8))
out=im.convert('RGBA'); out.putalpha(al); out.save(dst)
print(dst,out.size, round(bg.mean(),3))
