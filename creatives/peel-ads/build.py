"""Peel-reveal ad: owner's clip (0..CLIP s) + 2.8 s end card (last frame shrinks into a card on #121212,
MOCKERS, ONE offer '4 FOR THE PRICE OF 3', mockers.shop pill) + original comedy track (music.py) synced to the reveal.
Usage: python3 build.py <src.mp4> <reveal_s> <font.ttf> <workdir> <out.mp4>"""
import sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, R, font, wd, out = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
os.makedirs(wd, exist_ok=True)
W,H,FPS=1080,1920,30; CLIP=10.2; END=2.8; TOT=CLIP+END
Y=(251,205,6); CREAM=(245,238,220); INK=(18,18,18); BG=(18,18,18)
F=lambda s: ImageFont.truetype(font,s)
here=os.path.dirname(os.path.abspath(__file__))
subprocess.run(['python3',f'{here}/music.py',str(R),str(TOT),f'{wd}/music.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(CLIP-0.05),'-i',src,'-frames:v','1','-vf',f'scale={W}:{H}',f'{wd}/last.png'],check=True)
base=Image.open(f'{wd}/last.png').convert('RGB')
ease=lambda x: 1-(1-max(0,min(1,x)))**3
SC=0.52; CY=250
items=[('MOCKERS',F(150),Y,80,0.3),('4 FOR THE PRICE OF 3',F(78),Y,1300,0.5),
       ('hoodies & sweatshirts  •  until 31 Dec',F(44),CREAM,1405,0.7)]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
   '-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'{wd}/end.mp4'],stdin=subprocess.PIPE)
for i in range(int(END*FPS)):
    t=i/FPS; k=ease(t/0.5); sc=1-(1-SC)*k; cw,ch=int(W*sc),int(H*sc); cx=(W-cw)//2; cy=int(CY*k)
    fr=Image.new('RGB',(W,H),BG); card=base.resize((cw,ch),Image.LANCZOS)
    r=int(36*k); m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),r,fill=255)
    fr.paste(card,(cx,cy),m)
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    for txt,f,c,yy,st in items:
        a=ease((t-st)/0.4)
        if a>0: w=d.textlength(txt,font=f); d.text(((W-w)/2,yy+20*(1-a)),txt,font=f,fill=c+(int(255*a),))
    a=ease((t-0.95)/0.4)
    if a>0:
        f=F(60); txt='mockers.shop'; w=d.textlength(txt,font=f); bw,bh=w+90,104; bx=(W-bw)/2; by=1520+20*(1-a)
        d.rounded_rectangle((bx,by,bx+bw,by+bh),bh/2,fill=Y+(int(255*a),)); d.text((bx+45,by+14),txt,font=f,fill=INK+(int(255*a),))
    p.stdin.write(Image.alpha_composite(fr.convert('RGBA'),ov).convert('RGB').tobytes())
p.stdin.close(); p.wait()
fc=(f"[0:v]trim=0:{CLIP},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p,setsar=1[v0];"
    f"[1:v]fps={FPS},format=yuv420p,setsar=1[e];[v0][e]concat=n=2:v=1:a=0[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',f'{wd}/end.mp4','-i',f'{wd}/music.wav','-filter_complex',fc,
  '-map','[v]','-map','2:a','-c:v','libx264','-crf','19','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k',
  '-t',str(TOT),'-movflags','+faststart',out],check=True)
print('done',out)
