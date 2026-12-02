import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
BOLD='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
def font(s): return ImageFont.truetype(BOLD,s)
def ease(t): return t*t*(3-2*t)
def blurbg(im):
    b=im.copy(); s=max(W/b.width,H/b.height); b=b.resize((int(b.width*s)+2,int(b.height*s)+2))
    b=b.crop(((b.width-W)//2,(b.height-H)//2,(b.width-W)//2+W,(b.height-H)//2+H)).filter(ImageFilter.GaussianBlur(40))
    return Image.blend(b,Image.new('RGB',(W,H),'black'),0.45)
def text(d,y,s,size,fill='white',stroke=0):
    f=font(size); w=d.textlength(s,font=f); d.text(((W-w)/2,y),s,font=f,fill=fill,stroke_width=stroke,stroke_fill='black')
def cover(img,t,dur):   # artwork card: gentle scale-in on black
    k=1.0+0.08*ease(t/dur); im=img.resize((int(1000*k),int(1000*k)),Image.LANCZOS)
    f=Image.new('RGB',(W,H),'black'); f.paste(im,((W-im.width)//2,(H-im.height)//2-60)); return f
def zoom(img,t,dur,cx,cy,z1=1.0,z2=1.9):   # model photo: zoom into the print
    bg=blurbg(img); z=z1+(z2-z1)*ease(t/dur)
    s=W/img.width*z; im=img.resize((int(img.width*s),int(img.height*s)),Image.LANCZOS)
    # keep print point drifting to frame centre
    px,py=cx*im.width,cy*im.height; ox=W/2-px; oy=H/2-120-py
    ox=min(0,max(W-im.width,ox)) if im.width>=W else (W-im.width)/2
    f=bg.copy(); f.paste(im,(int(ox),int(oy))); return f
def caption(f,a,b=None):
    d=ImageDraw.Draw(f); d.rectangle((0,H-560,W,H-380),fill=(0,0,0)); text(d,H-545,a,58,'white')
    if b: text(d,H-470,b,46,(255,214,0))
    return f
src=lambda n: Image.open(f'src/{n}.jpg').convert('RGB')
S=[('cover',src('old-people-hoodie_0'),1.6,None),
   ('zoom',src('old-people-hoodie_1'),2.4,(0.50,0.40,'Oversized Hoodie','1,599 EGP')),
   ('cover',src('the-nicest-asshole-sweatshirt_0'),1.6,None),
   ('zoom',src('the-nicest-asshole-sweatshirt_1'),2.4,(0.43,0.38,'Oversized Sweatshirt','1,499 EGP')),
   ('cover',src('word-filter-hoodie_0'),1.6,None),
   ('zoom',src('word-filter-hoodie_1'),2.4,(0.50,0.45,'Oversized Hoodie','1,599 EGP')),
   ('end',None,3.0,None)]
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
   '-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-movflags','+faststart','mockers_reel_v1.mp4'],stdin=subprocess.PIPE)
for kind,img,dur,meta in S:
    n=int(dur*FPS)
    for i in range(n):
        t=i/FPS
        if kind=='cover':
            f=cover(img,t,dur); d=ImageDraw.Draw(f); text(d,260,'READ THIS.',64,(255,214,0))
        elif kind=='zoom':
            cx,cy,a,b=meta; f=caption(zoom(img,t,dur,cx,cy),a,b)
        else:
            f=Image.new('RGB',(W,H),(12,12,12)); d=ImageDraw.Draw(f)
            text(d,560,'MOCKERS',120,'white'); text(d,720,'90+ sarcastic designs',56,(200,200,200))
            text(d,880,'Hoodies 1,599 · Sweatshirts 1,499 EGP',50,'white')
            text(d,960,'Free shipping all over Egypt',50,(255,214,0)); text(d,1040,'Cash on delivery',50,(255,214,0))
            text(d,1220,'mockers.shop',64,'white')
            if t<0.4: f=Image.blend(Image.new('RGB',(W,H),'black'),f,t/0.4)
        p.stdin.write(np.asarray(f,dtype=np.uint8).tobytes())
p.stdin.close(); p.wait(); print('done')
