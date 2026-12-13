"""Recolour the man-A purple hoodie blank to an exact hex (median of the body = target). Usage: plum.py RRGGBB"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/nud/clean/'
h=sys.argv[1]; tgt=np.array([int(h[i:i+2],16) for i in (0,2,4)],np.float32)
im=np.asarray(Image.open(S+'A_hd_purple.png').convert('RGB')).astype(np.float32)
m0=np.load(S+'A_hd_purple_mask.npy'); m=ndimage.gaussian_filter((m0>0.5).astype(np.float32),1.2)
L=im@np.array([0.299,0.587,0.114],np.float32); ratio=np.clip(L/np.median(L[m>0.9]),0.25,2.2)
new=tgt*ratio[...,None]**0.9+np.clip(ratio-1,0,None)[...,None]*18
out=im*(1-m[...,None])+new*m[...,None]
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(S+'A_hd_plum.png'); np.save(S+'A_hd_plum_mask.npy',m0)
print(np.median(out[m>0.9].reshape(-1,3),0))
