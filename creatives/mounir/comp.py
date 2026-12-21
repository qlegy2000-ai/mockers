# Mounir tribute: stencil spray lettering on the Canva wall (base/wall.png 2160x2700)
import numpy as np, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
random.seed(7); np.random.seed(7)
import os
V=os.environ.get('VERT')=='1'   # 9:16 reel/story version
W,H=(2160,3840) if V else (2160,2700)
OY=680 if V else 0   # = TOP - CUT in extend916.py (760-80)
wall=Image.open('base/wall_steps_916.png' if V else 'base/wall_steps.png').convert('RGB')
F='fonts/'
def mask_text(txt,font,xy,anchor='la',direction=None,spacing=0):
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    kw=dict(font=font,fill=255,anchor=anchor)
    if direction: kw['direction']=direction
    d.text((xy[0],xy[1]+OY),txt,**kw); return m
def spray(img,mask,color,opac=0.92,over=10,drips=0):
    a=np.asarray(mask).astype(np.float32)/255
    # erode edges with noise (paint texture)
    n=np.random.rand(H,W).astype(np.float32)
    core=np.clip(a*(0.80+0.25*n),0,1)
    halo=np.asarray(mask.filter(ImageFilter.GaussianBlur(over))).astype(np.float32)/255
    speck=(np.random.rand(H,W)<halo*0.10).astype(np.float32)*0.6
    al=np.clip(np.maximum(core,halo*0.22+speck),0,1)
    if drips:
        ys,xs=np.nonzero(a[:, :]>0.5)
        dm=Image.new('L',(W,H),0); dd=ImageDraw.Draw(dm)
        for _ in range(drips):
            i=random.randrange(len(xs)); x,y=xs[i],ys[i]
            # use bottom-most pixel in that column
            col=np.nonzero(a[:,x]>0.5)[0]; y=col.max()
            L=random.randint(25,110); w=random.choice([3,4,5])
            dd.line([(x,y),(x,y+L)],fill=210,width=w); dd.ellipse([x-w,y+L-w,x+w,y+L+w],fill=210)
        dmask=np.asarray(dm.filter(ImageFilter.GaussianBlur(1))).astype(np.float32)/255
        al=np.maximum(al,dmask)
    # let wall texture show through (multiply-ish)
    base=np.asarray(img).astype(np.float32)
    lum=base.mean(2,keepdims=True)/255
    c=np.array(color,np.float32)[None,None,:]*(0.75+0.35*lum)
    al=(al*opac)[...,None]
    out=base*(1-al)+c*al
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))

img=wall
ink=(18,18,18); red=(178,20,26)
# THE KING : big stencil, left of the mic, upper-left empty wall
f1=ImageFont.truetype(F+'BigShouldersStencilDisplay.ttf',250)
img=spray(img,mask_text('THE',f1,(150,620)),ink,drips=0)
img=spray(img,mask_text('KING',f1,(150,860)),ink,drips=6)
# Arabic name
f2=ImageFont.truetype(F+'ReemKufi.ttf',150)
img=spray(img,mask_text('محمد منير',f2,(150,1290),anchor='ls',direction='rtl'),ink,over=7,drips=4)
# dates in red
f3=ImageFont.truetype(F+'BigShouldersStencilDisplay.ttf',96)
img=spray(img,mask_text('1954 – 2026',f3,(155,1420)),red,over=6)
# Mockers touch: small, low, quiet
f4=ImageFont.truetype(F+'BigShouldersStencilDisplay.ttf',66)
img=spray(img,mask_text('nothing to mock today.',f4,(1465,1120),anchor='ma'),ink,opac=0.85,over=5)
f5=ImageFont.truetype(F+'BigShouldersStencilDisplay.ttf',60)
tag=(2010,620-OY) if V else (2010,2470)   # vertical: top-right, clear of reel buttons/caption
img=spray(img,mask_text('MOCKERS',f5,tag,anchor='ra'),ink,opac=0.7,over=4)
if V:
    img.save('out/the_king_916_2160.png')
    img.resize((1080,1920),Image.LANCZOS).save('out/the_king_mounir_reel_story_1080x1920.jpg',quality=93)
else:
    img.save('out/the_king_2160.png')
    img.resize((1080,1350),Image.LANCZOS).save('out/the_king_mounir.jpg',quality=93)
