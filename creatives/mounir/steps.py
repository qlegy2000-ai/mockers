# Remove the climbing footprints and stencil new ones walking DOWN-right, away from the mic
import numpy as np, cv2, math, random
random.seed(3); np.random.seed(3)
img=cv2.imread('base/wall.png').astype(np.float32)
H,W=img.shape[:2]
lum=img.mean(2)
# 1) sprite from a clean footprint (right foot), drip cut off
sp=lum[905:1064,1262:1350].copy()
alpha=np.clip((128-sp)/55,0,1)
alpha[alpha<0.2]=0
# 2) mask of old footprints: dark pixels in the zone above/right of the mic
zone=np.zeros((H,W),np.uint8)
pts=np.array([[1060,0],[W,0],[W,1240],[1060,1240]],np.int32)
cv2.fillPoly(zone,[pts],1)
loc=cv2.GaussianBlur(lum,(0,0),25)
dark=(((lum<115)|(lum<loc-10))&(zone>0)).astype(np.uint8)
dark=cv2.dilate(dark,np.ones((15,15),np.uint8))
cv2.ellipse(dark,(2025,1140),(70,105),0,0,360,1,-1)  # faint ghost print
clean=cv2.inpaint(img.astype(np.uint8),dark*255,12,cv2.INPAINT_TELEA).astype(np.float32)
# put real wall grain back inside the patched area (high-freq from a clean patch 900px left)
hf=img-cv2.GaussianBlur(img,(0,0),6)
hf[cv2.dilate(dark,np.ones((9,9),np.uint8))>0]=0
src=np.roll(hf,900,axis=1)
m=cv2.GaussianBlur(dark.astype(np.float32),(0,0),4)[...,None]
clean=clean+src*m
# 3) stamp new steps: start beside the mic, walk down-right, shrinking + fading
direction=-21.0   # up-right, along the owner's markup (from the mic base)
S0=-80.0           # sprite toes point almost straight up
path=[];x,y=1235.0,2215.0
for k in range(6):
    sc=1.0-0.08*k; path.append((int(x),int(y),sc))
    st=205*sc; x+=st*math.cos(math.radians(direction)); y+=st*math.sin(math.radians(direction))
out=clean.copy()
for k,(x,y,s) in enumerate(path):
    op=0.95-0.065*k
    a=alpha.copy()
    if k%2==1: a=a[:,::-1]           # alternate left / right foot
    a=cv2.resize(a,None,fx=s,fy=s)
    # sprite toes point up (-90 deg); rotate to travel direction
    rot=-(direction-(S0 if k%2==0 else -180-S0))                # cv2 angle is counter-clockwise
    h,w=a.shape; c=(w/2,h/2)
    M=cv2.getRotationMatrix2D(c,rot,1.0)
    cos,sin=abs(M[0,0]),abs(M[0,1]); nw,nh=int(h*sin+w*cos),int(h*cos+w*sin)
    M[0,2]+=nw/2-c[0]; M[1,2]+=nh/2-c[1]
    a=cv2.warpAffine(a,M,(nw,nh))
    side=(42 if k%2==0 else -42)       # small left/right stagger across the path
    px=int(x+side*math.cos(math.radians(direction+90))-nw/2)
    py=int(y+side*math.sin(math.radians(direction+90))-nh/2)
    a=a*op*(0.85+0.3*np.random.rand(*a.shape))
    a=np.clip(a,0,1)[...,None]
    reg=out[py:py+nh,px:px+nw]
    ink=np.array([20,20,20],np.float32)*(0.8+0.4*reg.mean(2,keepdims=True)/255)
    out[py:py+nh,px:px+nw]=reg*(1-a)+ink*a
    # one thin drip on some steps
    if False:  # no drips (owner 21 Dec)
        dx=px+nw//2+random.randint(-10,10); dy=py+int(nh*0.8)
        L=random.randint(40,90)
        cv2.line(out,(dx,dy),(dx,dy+L),(25,25,25),3)
cv2.imwrite('base/wall_steps.png',np.clip(out,0,255).astype(np.uint8))
