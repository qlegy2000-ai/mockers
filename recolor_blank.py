#!/usr/bin/env python3
"""Recolour a blank WHITE garment photo to any garment colour, keeping folds and texture.
Garment mask = bright, low-chroma pixels (white tee) connected to the torso centre; shading is
transferred in linear light so dark colours keep realistic folds.
  python3 recolor_blank.py white.png "#RRGGBB" out.png [cx cy]"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from skimage import color
def lin(c): c=c/255.0; return np.where(c<=0.04045,c/12.92,((c+0.055)/1.055)**2.4)
def srgb(l): l=np.clip(l,0,1); return np.where(l<=0.0031308,12.92*l,1.055*l**(1/2.4)-0.055)*255
def mask_white(a, seed):
    lab=color.rgb2lab(a/255.0); L,ch=lab[...,0],np.hypot(lab[...,1],lab[...,2])
    m=(L>30)&(ch<11); m=ndi.binary_opening(m,iterations=2)
    lbl,_=ndi.label(m); k=lbl[seed[1],seed[0]]
    if k==0: k=np.bincount(lbl.ravel())[1:].argmax()+1
    m=ndi.binary_closing(lbl==k,iterations=4); m=ndi.binary_fill_holes(m)
    return ndi.gaussian_filter(m.astype(float),1.2)
def recolor(src,hexcol,out,seed=None):
    a=np.array(Image.open(src).convert('RGB')).astype(float); H,W=a.shape[:2]
    seed=seed or (W//2,int(H*0.45)); m=mask_white(a,seed)
    Y=(lin(a)*[0.2126,0.7152,0.0722]).sum(-1); ref=np.percentile(Y[m>0.9],85)
    s=np.clip(Y/ref,0,1.25)[...,None]
    tgt=lin(np.array([int(hexcol[i:i+2],16) for i in (1,3,5)],float))
    new=srgb(tgt*s)
    o=m[...,None]*new+(1-m[...,None])*a
    Image.fromarray(o.astype(np.uint8)).save(out); return m
if __name__=="__main__":
    seed=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else None
    recolor(sys.argv[1],sys.argv[2],sys.argv[3],seed)
