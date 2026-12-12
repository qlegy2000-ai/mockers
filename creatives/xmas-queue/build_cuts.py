"""Rebuild the 6 gift-line cut-outs from the rembg mattes (cut2/) + original photos (src2/), with all clean-ups."""
import numpy as np,cv2
from PIL import Image,ImageFilter
OUT='/home/user/mockers/creatives/xmas-queue/cutouts/'
CROP={109:1230,111:1880}
def unmix_hair(rgb,a,src):
    """Re-estimate alpha on dark hair edges against the local background colour (kills light fringes)."""
    bgm=(a<10).astype(float)
    B=cv2.GaussianBlur(src*bgm[...,None],(0,0),25)/np.maximum(cv2.GaussianBlur(bgm,(0,0),25),1e-3)[...,None]
    H=a.shape[0]; top=np.zeros_like(a,bool); top[:int(H*0.45)]=True
    lum=src.mean(2); Bl=B.mean(2)
    hair=((a>230)&(lum<Bl-50)&top).astype(float)
    F=cv2.GaussianBlur(src*hair[...,None],(0,0),10)/np.maximum(cv2.GaussianBlur(hair,(0,0),10),1e-3)[...,None]
    dist=cv2.distanceTransform((a>230).astype(np.uint8),cv2.DIST_L2,5)
    zone=top&(dist<35)&(a>0)&(cv2.GaussianBlur(hair,(0,0),10)>0.02)&(lum<Bl+10)
    BF=B-F; n=(BF**2).sum(2)
    al=np.clip(((B-src)*BF).sum(2)/np.maximum(n,1),0,1)*255
    a=a.copy(); a[zone]=np.minimum(a[zone],al[zone]); rgb=rgb.copy(); rgb[zone]=F[zone]
    return rgb,a
def tight_hair(rgb,a,src):
    """Pull the matte in ~2px on the head and paint edge pixels with the local hair colour (no light fringe, crisp edge)."""
    H=a.shape[0]; top=np.zeros_like(a,bool); top[:int(H*0.45)]=True
    ae=cv2.GaussianBlur(cv2.erode(a.astype(np.uint8),np.ones((5,5),np.uint8)).astype(float),(0,0),1.0)
    lum=src.mean(2); hair=((a>240)&(lum<70)&top).astype(float)
    F=cv2.GaussianBlur(src*hair[...,None],(0,0),6)/np.maximum(cv2.GaussianBlur(hair,(0,0),6),1e-3)[...,None]
    near=top&(a<250)&(cv2.GaussianBlur(hair,(0,0),6)>0.05)
    a=a.copy(); a[top]=ae[top]; rgb=rgb.copy(); rgb[near]=F[near]
    return rgb,a
for k in [105,106,107,109,110,111]:
    A=np.array(Image.open(f'cut2/{k}.png').convert('RGBA')).astype(float)
    src=np.array(Image.open(f'src2/{k}.jpg').convert('RGB')).astype(float)
    rgb,a=src.copy(),A[...,3]
    m=(a>100).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(m,8)
    big=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); a=a*cv2.dilate((lab==big).astype(np.uint8),np.ones((15,15),np.uint8))
    if k==110: rgb,a=unmix_hair(rgb,a,src)
    if k==109: rgb,a=tight_hair(rgb,a,src)
    a=np.clip((a-40)/175*255,0,255)
    im=Image.fromarray(np.dstack([rgb,a]).clip(0,255).astype(np.uint8))
    im.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(0.6)))
    if k in CROP: im=im.crop((0,0,im.width,CROP[k]))
    im=im.crop(im.getbbox()); im=im.resize((round(im.width*1000/im.height),1000),Image.LANCZOS)
    B=np.array(im)
    if k==110: B[845:,443:,3]=0; B[800:845,475:,3]=0                 # bench/wall patch beside the hoodie
    if k==106:                                                         # grey hair tie behind the neck
        yy,xx=np.mgrid[0:B.shape[0],0:B.shape[1]]
        edge=np.interp(yy,[168,222,275],[427,415,413])     # neck outline under the ear (x per row)
        cut=(yy>=168)&(yy<=275)&(xx>edge)&(xx<480)
        al=B[...,3].copy(); al[cut]=0; sm=cv2.GaussianBlur(al,(0,0),0.9)
        zone=(yy>=162)&(yy<=281)&(xx>=405)&(xx<=486); al[zone]=sm[zone]; B[...,3]=al
    if k==105:                                                         # blurred street bit at the hood collar: cut along the collar's slope
        yy,xx=np.mgrid[0:B.shape[0],0:B.shape[1]]
        cut=(yy>=232)&(yy<=268)&(xx>=372)&(xx<=410)&(xx> 372+ (yy-232)*0.15)
        al=B[...,3].copy(); al[cut]=0; sm=cv2.GaussianBlur(al,(0,0),1.0)
        zone=(yy>=226)&(yy<=274)&(xx>=366)&(xx<=414); al[zone]=sm[zone]; B[...,3]=al
    if k in (107,110):                                                 # grey rim on white garments
        a2=cv2.erode(B[...,3],np.ones((3,3),np.uint8)); B[...,3]=cv2.GaussianBlur(a2,(0,0),0.7)
    im=Image.fromarray(B); im=im.crop(im.getbbox()); im.save(OUT+f'mk-line-{k}.png',optimize=True); print(k,im.size)

# ---- coloured additions (13 Dec): store photos, cut from cut3/ + src3/ ----
CROP3={'boobs':1420,'duck':1420}
for k in ['bsad','oldp','duck','boobs']:
    A=np.array(Image.open(f'cut3/{k}.png').convert('RGBA')).astype(float)
    src=np.array(Image.open(f'src3/{k}.jpg').convert('RGB')).astype(float)
    a=A[...,3]
    m=(a>100).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(m,8)
    big=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); a=a*cv2.dilate((lab==big).astype(np.uint8),np.ones((15,15),np.uint8))
    a=np.clip((a-40)/175*255,0,255)
    im=Image.fromarray(np.dstack([src,a]).clip(0,255).astype(np.uint8))
    im.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(0.6)))
    if k in CROP3: im=im.crop((0,0,im.width,CROP3[k]))
    im=im.crop(im.getbbox()); im=im.resize((round(im.width*1000/im.height),1000),Image.LANCZOS)
    im.save(OUT+f'mk-line-{k}.png',optimize=True); print(k,im.size)
import shutil; shutil.copy('final/mk-queue-26.png',OUT+'mk-line-sameshit.png')
