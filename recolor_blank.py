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
def mask_white(a, seed, ch_max=11, y_max=None, grow=0):
    lab=color.rgb2lab(a/255.0); L,ch=lab[...,0],np.hypot(lab[...,1],lab[...,2])
    m=(L>30)&(ch<ch_max)
    # remove the studio background: pixels close to the border colour and connected to the border
    edge=np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]]); bg=np.median(edge,0)
    near=np.sqrt(((lab-bg)**2).sum(-1))<5
    bl,_=ndi.label(near); bids=set(np.unique(np.concatenate([bl[0],bl[-1],bl[:,0],bl[:,-1]])))-{0}
    m&=~np.isin(bl,list(bids))
    if y_max: m[int(a.shape[0]*y_max):]=False   # cut at the shirt hem (light trousers)
    m=ndi.binary_opening(m,iterations=2)
    lbl,n=ndi.label(m)
    border=set(np.unique(np.concatenate([lbl[0],lbl[-1],lbl[:,0],lbl[:,-1]])))-{0}
    k=lbl[seed[1],seed[0]]
    if k==0 or k in border:   # seed missed, or garment merged with a light background
        sizes=np.bincount(lbl.ravel()); sizes[0]=0
        for b in border: sizes[b]=0
        k=sizes.argmax()
    m=ndi.binary_closing(lbl==k,iterations=4); m=ndi.binary_fill_holes(m)
    if grow: m=ndi.binary_dilation(m,iterations=grow)   # take in the light anti-aliased rim
    return ndi.gaussian_filter(m.astype(float),1.2)
def cotton(img,strength=0.035,seed=3):
    """Subtle jersey-knit texture: fine grain plus a faint vertical knit rib, so AI shirts don't look like plastic."""
    H,W=img.shape[:2]; r=np.random.default_rng(seed)
    g=ndi.gaussian_filter(r.normal(0,1,(H,W)),0.7)
    rib=np.sin(np.arange(W)*2*np.pi/3.2)[None,:]*ndi.gaussian_filter(r.normal(0,1,(H,W)),[3,0.4])
    t=1+strength*(g/g.std())+strength*0.6*(rib/max(rib.std(),1e-6))
    return np.clip(img*t[...,None],0,255)
def recolor(src,hexcol,out,seed=None,ch_max=11,y_max=None,grow=0,texture=0.0):
    a=np.array(Image.open(src).convert('RGB')).astype(float); H,W=a.shape[:2]
    seed=seed or (W//2,int(H*0.45)); m=mask_white(a,seed,ch_max,y_max,grow)
    Y=(lin(a)*[0.2126,0.7152,0.0722]).sum(-1); ref=np.percentile(Y[m>0.9],85)
    s=np.clip(Y/ref,0,1.25)[...,None]
    tgt=lin(np.array([int(hexcol[i:i+2],16) for i in (1,3,5)],float))
    new=srgb(tgt*s)
    if texture: new=cotton(new,texture)
    o=m[...,None]*new+(1-m[...,None])*a
    Image.fromarray(o.astype(np.uint8)).save(out); return m
if __name__=="__main__":
    seed=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else None
    recolor(sys.argv[1],sys.argv[2],sys.argv[3],seed)
