# 4:5 wall (2160x2700) -> 9:16 (2160x3840). Top: a left-right flipped copy of the real wall (no mirror axis),
# crossfaded over 160 rows into the real wall. Bottom: pavement stretched (closer ground) + grain + slight shade.
import numpy as np, cv2
np.random.seed(5)
w=cv2.imread('base/wall_steps.png').astype(np.float32)
H,W=w.shape[:2]; CUT=80; OV=160; TOP=760
wall=w[CUT:H-120]
ext=w[CUT:CUT+TOP+OV,::-1]                 # same kind of concrete, different layout
t=np.linspace(0,1,OV)[:,None,None]
blend=ext[TOP:]*(1-t)+wall[:OV]*t
top=np.concatenate([ext[:TOP],blend],0)
pav=w[H-120:]
need=3840-(TOP+OV)-(wall.shape[0]-OV)
big=cv2.resize(pav,(W,need),interpolation=cv2.INTER_CUBIC)
big=big+np.random.normal(0,6,big.shape).astype(np.float32)
big*=np.linspace(1.0,0.82,need)[:,None,None]
out=np.concatenate([top,wall[OV:],big],0)
cv2.imwrite('base/wall_steps_916.png',np.clip(out,0,255).astype(np.uint8))
print(out.shape, 'offset', TOP)   # original row r -> r - CUT + TOP
