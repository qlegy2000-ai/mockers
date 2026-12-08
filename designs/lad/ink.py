# one-colour ink: darkness -> alpha, single ink colour
import sys
from PIL import Image
import numpy as np
src,dst,hexc=sys.argv[1],sys.argv[2],sys.argv[3]
im=Image.open(src).convert('L'); a=np.asarray(im).astype(float)
alpha=np.clip((235-a)/(235-40),0,1)*255
c=tuple(int(hexc[i:i+2],16) for i in (0,2,4))
out=np.zeros(a.shape+(4,),'uint8'); out[...,:3]=c; out[...,3]=alpha.astype('uint8')
Image.fromarray(out).save(dst); print(dst)
