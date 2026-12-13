"""Mirror-selfie customer story ad: trim 0.2-21.85 s (drops blurry first frame + the PUMA tee part),
hook line on top for 3 s, 3 s offer end card, own beat instead of the story music.
Usage: python3 build.py <src.mp4> <Fredoka.ttf> <workdir> <out.mp4>"""
import sys, subprocess, numpy as np, wave
from PIL import Image, ImageDraw, ImageFont
src, font, wd, out = sys.argv[1:5]
W,H=1080,1920; import os; T0,T1=float(os.environ.get('T0',0.2)),float(os.environ.get('T1',21.85)); CLIP=T1-T0; END=3.4; DUR=CLIP+END
Y='#FBCD06'; NAVY=(14,20,38); CREAM=(245,238,220)
def F(sz,v='Bold'):
    f=ImageFont.truetype(font,sz); f.set_variation_by_name(v); return f
def centred(d,y,txt,f,fill):
    w=d.textlength(txt,font=f); d.text(((W-w)/2,y),txt,font=f,fill=fill)
# hook overlay (transparent), pill behind text
hk=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(hk)
f=F(66,'SemiBold'); lines=['Not an ad.','Well… now it is.']
y=150
for ln in lines:
    w=d.textlength(ln,font=f); d.rounded_rectangle(((W-w)/2-28,y-10,(W+w)/2+28,y+86),24,fill=(0,0,0,150)); d.text(((W-w)/2,y),ln,font=f,fill=Y); y+=104
hk.save(f'{wd}/hook.png')
# end card
ec=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(ec)
centred(d,420,'MOCKERS',F(190),Y)
centred(d,700,'Love them too?',F(92,'SemiBold'),CREAM)
rows=[('Free tee with any 2 hoodies',Y),('or sweatshirts',Y),('Buy 3, get the 4th FREE',Y),('Free delivery • Cash on delivery',CREAM),('until 31 Dec',CREAM)]
y=900
for t,c in rows:
    centred(d,y,t,F(64,'SemiBold'),c); y+=96
centred(d,1500,'mockers.shop',F(84),Y)
ec.save(f'{wd}/end.png')
# beat
SR=44100; BPM=110; b=60/BPM; N=int(SR*DUR); a=np.zeros(N); t=lambda x: np.arange(int(SR*x))/SR
rng=np.random.default_rng(3)
def add(s,at):
    i=int(at*SR); j=min(N,i+len(s)); a[i:j]+=s[:j-i]
kick=np.sin(2*np.pi*(45+80*np.exp(-t(.3)*30))*t(.3))*np.exp(-t(.3)*10)
snap=rng.normal(0,1,len(t(.12)))*np.exp(-t(.12)*30)
hat=np.diff(rng.normal(0,1,len(t(.04))),prepend=0)*np.exp(-t(.04)*100)
chords=[(220,277.2,329.6),(185,233.1,277.2),(146.8,185,220),(164.8,207.7,246.9)]
for k in range(int(DUR/b)):
    at=k*b
    if abs(at-CLIP)<b*0.6: continue
    add(kick*0.8,at)
    if k%2: add(snap*0.3,at)
    add(hat*0.15,at+b/2)
    if k%4==0:
        ch=chords[(k//4)%4]; d4=b*4; env=np.minimum(1,t(d4)*8)*np.exp(-t(d4)*0.6)
        pad=sum(np.sin(2*np.pi*f*t(d4))+0.3*np.sin(4*np.pi*f*t(d4)) for f in ch)/3*env
        add(pad*0.22,at); add(np.sin(2*np.pi*ch[0]/4*t(d4))*env*0.4,at)
imp=np.sin(2*np.pi*(30+180*np.exp(-t(1.0)*6))*t(1.0))*np.exp(-t(1.0)*3); add(imp*0.8,CLIP)
fd=np.ones(N); fd[-int(SR*.7):]=np.linspace(1,0,int(SR*.7)); a*=fd; a=a/np.abs(a).max()*0.85
w=wave.open(f'{wd}/beat.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
fc=(f"[0:v]trim={T0}:{T1},setpts=PTS-STARTPTS,scale={W}:{H},fps=30,format=yuv420p[v0];"
    f"[1:v]format=rgba,fade=out:st=2.6:d=0.4:alpha=1[hk];"
    f"[v0][hk]overlay=0:0:enable='lt(t,3)'[v1];"
    f"[2:v]scale={W}:{H},fps=30,format=yuv420p,trim=0:{END},setpts=PTS-STARTPTS[e];"
    f"[v1][e]concat=n=2:v=1:a=0[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-loop','1','-t','3','-i',f'{wd}/hook.png',
  '-loop','1','-t',str(END),'-i',f'{wd}/end.png','-i',f'{wd}/beat.wav','-filter_complex',fc,
  '-map','[v]','-map','3:a','-c:v','libx264','-crf','20','-preset','slow','-pix_fmt','yuv420p',
  '-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],check=True)
