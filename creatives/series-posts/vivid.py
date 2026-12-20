import sys, numpy as np, cv2
src, out, maskout = sys.argv[1:4]
tgt = np.array([float(v) for v in sys.argv[4].split(',')])  # target Lab a,b (opencv units)
lift = float(sys.argv[5])
im = cv2.imread(src); H,W = im.shape[:2]
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int)
b,g,r = [im[...,i].astype(int) for i in range(3)]
cand = (hsv[...,2] < 120) & (r >= g-2) & (b >= g-2) & ((r+b)/2 - g >= 2)
box = np.zeros_like(cand); box[700:2140, 600:1980] = True
cand &= box; cand[:880, 1560:] = False; cand[:800, 1545:] = False; cand[:735, 1450:] = False; cand[:1000, 1720:] = False
cand = cv2.morphologyEx(cand.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9,9),np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(cand)
seed = lab[1400, 1290]
m = (lab == seed).astype(np.uint8)
# fill holes
cnts,_ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
m2 = np.zeros_like(m); cv2.drawContours(m2, cnts, -1, 1, -1)
# keep hole-fill but re-exclude non-dark (face/hands) pixels
m2[(hsv[...,2] > 140)] = 0
soft = cv2.GaussianBlur(m2.astype(np.float32), (0,0), 3)
cv2.imwrite(maskout, (soft*255).astype(np.uint8))
L = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
Ln = L.copy()
# solid chroma: blend toward target a,b; keep L detail, lift L slightly and even out blotches
Lc = L[...,0]
base = cv2.GaussianBlur(Lc, (0,0), 25)
detail = Lc - base
med = np.median(Lc[m2>0])
FL=float(sys.argv[6]) if len(sys.argv)>6 else 0.75; KEEP=float(sys.argv[7]) if len(sys.argv)>7 else 0.25
base2 = med + (base-med)*FL   # flatten big blotches, keep fold shading
Ln[...,0] = base2 + detail + lift
Ln[...,1] = tgt[0] + (L[...,1]-np.median(L[...,1][m2>0]))*KEEP
Ln[...,2] = tgt[1] + (L[...,2]-np.median(L[...,2][m2>0]))*KEEP
res = cv2.cvtColor(np.clip(Ln,0,255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)
o = im*(1-soft[...,None]) + res*soft[...,None]
cv2.imwrite(out, o.astype(np.uint8))
med_bgr = np.median(o[m2>0].reshape(-1,3),0); print('mask px', m2.sum(), 'median RGB', med_bgr[::-1])
print('orig median Lab', np.median(L[m2>0].reshape(-1,3),0))
