"""v2: no hook line; ending = her last frame shrinks into a rounded card on #121212,
MOCKERS above, offer lines + mockers.shop pill below, staggered in.
Usage: python3 build2.py <src.mp4> <Fredoka.ttf> <workdir(with beat.wav from build.py)> <out.mp4>"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, font, wd, out = sys.argv[1:5]
W,H=1080,1920; import os; T0,T1=float(os.environ.get('T0',0.2)),float(os.environ.get('T1',21.85)); CLIP=T1-T0; END=3.4; FPS=30
Y=(251,205,6); CREAM=(245,238,220); INK=(18,18,18)
def F(sz,v='Bold'):
    f=ImageFont.truetype(font,sz); f.set_variation_by_name(v); return f
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(T1-0.05),'-i',src,'-frames:v','1','-vf',f'scale={W}:{H}',f'{wd}/last.png'],check=True)
base=Image.open(f'{wd}/last.png').convert('RGB')
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
BG=(18,18,18); SC=0.5; CY=300  # card scale + top
items=[('MOCKERS',F(150),Y,95,0.35),('Free tee with any 2 hoodies',F(56,'SemiBold'),CREAM,1310,0.6),
       ('Buy 3, get the 4th FREE',F(56,'SemiBold'),CREAM,1385,0.75),('until 31 Dec',F(40,'Medium'),(190,185,170),1462,0.9)]
n=int(END*FPS)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
   '-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'{wd}/end.mp4'],stdin=subprocess.PIPE)
for i in range(n):
    t=i/FPS; k=ease(t/0.55)
    sc=1-(1-SC)*k; cw,ch=int(W*sc),int(H*sc); cx=(W-cw)//2; cy=int(CY*k)
    fr=Image.new('RGB',(W,H),BG)
    card=base.resize((cw,ch),Image.LANCZOS)
    r=int(36*k); m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),r,fill=255)
    if k>0.05:
        sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((cx,cy+14,cx+cw,cy+ch+14),r,fill=int(150*k))
        fr=Image.composite(Image.new('RGB',(W,H),(0,0,0)),fr,sh.filter(ImageFilter.GaussianBlur(24)))
    fr.paste(card,(cx,cy),m)
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    for txt,f,c,yy,st in items:
        a=ease((t-st)/0.45)
        if a<=0: continue
        w=d.textlength(txt,font=f); d.text(((W-w)/2,yy+24*(1-a)),txt,font=f,fill=c+(int(255*a),))
    a=ease((t-1.1)/0.45)
    if a>0:
        f=F(60); txt='mockers.shop'; w=d.textlength(txt,font=f); bw,bh=w+90,104; bx=(W-bw)/2; by=1535+24*(1-a)
        d.rounded_rectangle((bx,by,bx+bw,by+bh),bh/2,fill=Y+(int(255*a),)); d.text((bx+45,by+15),txt,font=f,fill=INK+(int(255*a),))
    fr=Image.alpha_composite(fr.convert('RGBA'),ov).convert('RGB')
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
fc=(f"[0:v]trim={T0}:{T1},setpts=PTS-STARTPTS,scale={W}:{H},fps={FPS},format=yuv420p,setsar=1[v0];"
    f"[1:v]fps={FPS},format=yuv420p,setsar=1[e];[v0][e]concat=n=2:v=1:a=0[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',f'{wd}/end.mp4','-i',f'{wd}/beat.wav','-filter_complex',fc,
  '-map','[v]','-map','2:a','-c:v','libx264','-crf','20','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k',
  '-af',f'afade=t=out:st={CLIP+END-0.75:.2f}:d=0.75','-t',str(CLIP+END),'-movflags','+faststart',out],check=True)
