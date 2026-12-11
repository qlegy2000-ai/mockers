"""Premium solid-fabric clean: garment mask -> uniform chroma, smooth shading (folds) kept,
seams/edges kept (strong detail), blotches (weak mid detail) removed, fine even knit grain added."""
import sys, numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
from skimage import color
def gmask(lab, rgba_a=None, seed=None, tol=None):
    H,W=lab.shape[:2]
    sy,sx=seed or (int(H*.5),W//2)
    c=lab[sy-60:sy+60,sx-80:sx+80].reshape(-1,3); ref=np.median(c,0)
    n=lab[...,1:]/(lab[...,:1]+8); nr=ref[1:]/(ref[0]+8)
    d=np.sqrt(((n-nr)**2).sum(-1))*(ref[0]+8)*1.3+0.12*np.abs(lab[...,0]-ref[0])
    d=d+np.maximum(lab[...,0]-ref[0]-25,0)   # not much lighter than fabric (skin/background)
    t=tol or (9+0.08*ref[0])
    if ref[0]>75:   # light garment on light background: lightness + warmth decide
        d=np.abs(lab[...,0]-ref[0])*0.9+np.sqrt(((lab[...,1:]-ref[1:])**2).sum(-1))*2.2
        d=d+np.maximum(ref[0]-lab[...,0]-12,0)*0.6
        t=tol or 9
    m=d<t
    m=ndi.binary_opening(m,iterations=2)
    lbl,n=ndi.label(m); m=lbl==lbl[sy,sx] if lbl[sy,sx] else lbl==(np.bincount(lbl.ravel())[1:].argmax()+1)
    m=ndi.binary_closing(m,iterations=4); m=ndi.binary_fill_holes(m)
    return m,ref
def clean(inp,out,seed=None,tol=None,grain=0.9,dbg=None,init=None):
    a=np.asarray(Image.open(inp).convert('RGB')).astype(np.float32)
    lab=color.rgb2lab(a/255); H,W=lab.shape[:2]
    m,ref=gmask(lab,seed=seed,tol=tol)
    if init is not None:   # same model/pose in another colour: refine its mask with GrabCut
        im0=np.load(init); img=a.astype(np.uint8)[...,::-1].copy()
        gc=np.full(im0.shape,cv2.GC_BGD,np.uint8)
        gc[ndi.binary_dilation(im0,iterations=25)]=cv2.GC_PR_BGD
        gc[im0]=cv2.GC_PR_FGD
        gc[ndi.binary_erosion(im0,iterations=18)]=cv2.GC_FGD
        bg=np.zeros((1,65));fg=np.zeros((1,65))
        cv2.grabCut(img,gc,None,bg,fg,5,cv2.GC_INIT_WITH_MASK)
        m=(gc==cv2.GC_FGD)|(gc==cv2.GC_PR_FGD)
        lbl,n=ndi.label(m); m=lbl==(np.bincount(lbl.ravel())[1:].argmax()+1); m=ndi.binary_fill_holes(m)
        H,W=m.shape; c=lab[int(H*.45):int(H*.55),W//2-80:W//2+80].reshape(-1,3); ref=np.median(c,0)
    np.save(out.replace('.png','_mask.npy'),m)
    mf=m.astype(np.float32)
    def blur(x,s):
        return ndi.gaussian_filter(np.where(m,x,0),s)/np.maximum(ndi.gaussian_filter(mf,s),1e-3)
    L=lab[...,0].astype(np.float32)
    big=blur(L,22)                       # folds / lighting
    big=cv2.bilateralFilter(big.astype(np.float32),15,3,15)
    det=L-big
    # keep strong structure (seams, pocket, cuffs, fold creases), drop weak mottling
    a1=np.abs(ndi.gaussian_filter(det,1.2))
    lo,hi=(1.3,4.5) if ref[0]<60 else (1.8,5.5)
    k=np.clip((a1-lo)/(hi-lo),0,1)**1.5
    Ln=big+det*k
    # gentle shading-compression: kill large blotchy luminance swings but keep folds
    Ln=Ln+0.0
    rng=np.random.default_rng(7)
    g=ndi.gaussian_filter(rng.normal(0,1,(H,W)),(1.1,0.55)); g=g/g.std()   # fine knit (vertical wales)
    g2=ndi.gaussian_filter(rng.normal(0,1,(H,W)),3); g2=g2/g2.std()        # soft fleece body
    Ln=Ln+grain*(g*1.0+0.35*g2)*(0.75 if ref[0]<30 else (0.5 if ref[0]>75 else 1.0))
    ab=np.stack([np.full((H,W),ref[1]),np.full((H,W),ref[2])],-1)
    rgb=np.clip(color.lab2rgb(np.dstack([Ln,ab]))*255,0,255)
    soft=ndi.gaussian_filter(mf,1.2)[...,None]
    res=soft*rgb+(1-soft)*a
    Image.fromarray(res.astype(np.uint8)).save(out)
    if dbg:
        o=a.copy(); o[~m]=o[~m]*0.3+np.array([255,0,0])*0.7; Image.fromarray(o.astype(np.uint8)).resize((W//3,H//3)).save(dbg)
    return m.mean()
if __name__=='__main__':
    print(clean(sys.argv[1],sys.argv[2],dbg=sys.argv[3] if len(sys.argv)>3 else None,tol=float(sys.argv[4]) if len(sys.argv)>4 and sys.argv[4]!='-' else None,init=sys.argv[5] if len(sys.argv)>5 else None))
