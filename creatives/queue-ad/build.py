"""'Now serving' queue ad: the website gift-line models, 3x faster (1.5 s each, site = 4.5 s),
each with category, colour, price (+ real compare-at), hook first, offer ticket at the end, own beat.
Usage: python3 build.py <Fredoka.ttf> <workdir> <out.mp4>"""
import sys, json, subprocess, numpy as np, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter
font, wd, out = sys.argv[1:4]
ROOT='/home/user/mockers/creatives/xmas-queue'
W,H,FPS=1080,1920,30; STEP=1.5; MOVE=0.32; END=3.6
BG=(240,236,228); INK=(20,20,20); Y=(251,205,6); GREY=(120,116,108)
MONO='/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Regular.ttf'; MONOB='/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'
def F(sz,v='Bold'):
    f=ImageFont.truetype(font,sz); f.set_variation_by_name(v); return f
def M(sz,b=False): return ImageFont.truetype(MONOB if b else MONO,sz)
P={p['cut']:p for p in json.load(open(f'{ROOT}/people.json'))}
ORDER=['mk-line-oldp.png','mk-line-mill.png','mk-line-bsad.png','mk-line-sameshit.png','mk-line-107.png','mk-line-106.png',
       'mk-line-110.png','mk-line-111.png','mk-line-boobs.png','mk-line-109.png','mk-line-therapy.png']
NAME={'mk-line-110.png':'DWIGHT · THE OFFICE','mk-line-therapy.png':"I DON'T DO THERAPY"}
COL={'Beetroot':'Beetroot Purple'}
people=[]
for c in ORDER:
    p=P[c]; im=Image.open(f'{ROOT}/cutouts/{c}').convert('RGBA')
    hood='Hoodie' in p['title']
    nm=NAME.get(c, p['title'].replace(' Oversized Hoodie','').replace(' Oversized Sweatshirt',''))
    people.append(dict(im=im,name=nm,cat='OVERSIZED HOODIE' if hood else 'OVERSIZED SWEATSHIRT',
        colour=COL.get(p['colour'],p['colour']).upper(),price=p['price'],was=2150 if hood else 1999))
N=len(people); MH=1110  # model height on screen
def scaled(im,h):
    return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
big=[scaled(p['im'],MH) for p in people]
# background queue copies (blurred, faded)
def ghost(im,h):
    g=scaled(im,h).filter(ImageFilter.GaussianBlur(5)); a=g.split()[3].point(lambda v:int(v*0.55))
    rgb=Image.blend(g.convert('RGB'),Image.new('RGB',g.size,BG),0.35); rgb.putalpha(a); return rgb
gh=[ghost(p['im'],int(MH*0.86)) for p in people]
FLOOR=1415
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def eout(x): x=max(0,min(1,x)); return 1-(1-x)**3
def txt(d,xy,s,f,fill,anchor='la'): d.text(xy,s,font=f,fill=fill,anchor=anchor)
grain=np.random.default_rng(2).normal(0,4,(H,W,1)).astype(np.int16)
TOTAL=N*STEP+END; nf=int(TOTAL*FPS)
def frame(t):
    fr=Image.new('RGBA',(W,H),BG+(255,)); d=ImageDraw.Draw(fr)
    k=min(int(t//STEP),N-1); lt=t-k*STEP; mv=ease(lt/MOVE) if k>0 else 1.0
    endt=t-N*STEP
    if endt<0:
        # ghosts: next two in line, to the left behind
        for j,off in ((2,-330),(1,-170)):
            i=k+j
            if i<N:
                g=gh[i]; x=W//2+off-g.width//2+int((1-mv)*160); fr.alpha_composite(g,(x,FLOOR-g.height))
        # outgoing (previous) slides right & fades, incoming from left queue position
        if k>0 and mv<1:
            o=big[k-1]; x=W//2-o.width//2+int(mv*W*0.9)
            fr.alpha_composite(o,(x,FLOOR-o.height))
        m=big[k]; x=W//2-m.width//2+int((1-mv)*-170); s=0.86+0.14*mv
        if s<1: mm=m.resize((int(m.width*s),int(m.height*s)),Image.LANCZOS); x=W//2-mm.width//2+int((1-mv)*-170)
        else: mm=m
        sh=Image.new('RGBA',(W,60),(0,0,0,0)); ImageDraw.Draw(sh).ellipse((W//2-260,10,W//2+260,50),fill=(0,0,0,60))
        fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)),(0,FLOOR-35))
        fr.alpha_composite(mm,(x,FLOOR-mm.height))
    # header
    d=ImageDraw.Draw(fr)
    txt(d,(60,70),'NOW SERVING  ·  GIFT SEASON  ·  UNTIL 31 DEC',M(26),GREY)
    hook=t<2.2
    if hook:
        a=1 if t<1.9 else 1-(t-1.9)/0.3
        f1=F(72); s1='Unsolicited opinions.'
        txt(d,(60,118),s1,f1,INK+(int(255*a),))
        f2=F(72); s2='Now in fleece.'; w2=d.textlength(s2,font=f2)
        d.rounded_rectangle((52,200,60+w2+16,286),14,fill=Y+(int(255*a),)); txt(d,(68,201),s2,f2,INK+(int(255*a),))
    else:
        txt(d,(60,118),'Say less. Wear it.',F(64),INK)
    if endt<0:
        p=people[k]; ia=eout((lt-0.12)/0.3) if k>0 else eout(lt/0.3)
        # progress ticket dots
        y0=1455; d.line((60,y0,W-60,y0),fill=Y,width=4)
        for i in range(N):
            cx=60+i*(W-120)/(N-1); on=i==k
            r=17 if on else 12
            d.rounded_rectangle((cx-r,y0-r,cx+r,y0+r),5,fill=INK if on else Y)
            if on: txt(d,(cx,y0),f'{i+1:02d}',M(16,True),Y,'mm')
        A=int(255*ia); dy=int(18*(1-ia))
        d.rounded_rectangle((60,1500+dy,262,1540+dy),6,fill=INK+(A,)); txt(d,(161,1520+dy),'NOW SERVING',M(22,True),Y+(A,),'mm')
        txt(d,(60,1560+dy),'No.',F(44,'SemiBold'),INK+(A,)); txt(d,(140,1535+dy),f'{k+1:02d}',F(120),INK+(A,))
        txt(d,(330,1560+dy),p['name'],F(60 if len(p['name'])<16 else 46),INK+(A,))
        txt(d,(332,1640+dy),f"{p['cat']}  ·  {p['colour']}",M(28),GREY+(A,))
        pf=F(58); ps=f"LE {p['price']:,}"; txt(d,(330,1685+dy),ps,pf,INK+(A,))
        wx=330+d.textlength(ps,font=pf)+24; ws=f"LE {p['was']:,}"; wf=F(40,'Medium')
        txt(d,(wx,1703+dy),ws,wf,GREY+(A,)); ww=d.textlength(ws,font=wf); d.line((wx,1729+dy,wx+ww,1729+dy),fill=GREY+(A,),width=3)
    else:
        # offer ticket
        a=eout(endt/0.45); dy=int(80*(1-a)); A=int(255*a)
        tx0,ty0,tx1,ty1=90,440+dy,W-90,1390+dy
        tk=Image.new('RGBA',(W,H),(0,0,0,0)); td=ImageDraw.Draw(tk)
        td.rounded_rectangle((tx0,ty0,tx1,ty1),36,fill=INK+(A,))
        for cy in (ty0+300,):
            td.ellipse((tx0-34,cy-34,tx0+34,cy+34),fill=(0,0,0,0)); td.ellipse((tx1-34,cy-34,tx1+34,cy+34),fill=(0,0,0,0))
        fr.alpha_composite(tk)
        d=ImageDraw.Draw(fr)
        for cx in (tx0,tx1): d.ellipse((cx-34,ty0+300-34,cx+34,ty0+300+34),fill=BG)
        for x in range(tx0+60,tx1-60,34): d.line((x,ty0+300,x+16,ty0+300),fill=(80,80,80,A),width=3)
        txt(d,(W//2,ty0+80),'YOUR NUMBER IS UP',M(30,True),Y+(A,),'mm')
        txt(d,(W//2,ty0+185),'MOCKERS',F(150),Y+(A,),'mm')
        rows=[('Buy 3, get the 4th',F(70),(245,238,220)),('FREE',F(110),Y),('Free tee with any 2',F(62,'SemiBold'),(245,238,220)),
              ('Free delivery · Cash on delivery',F(44,'Medium'),(200,195,185)),('until 31 Dec',F(40,'Medium'),(200,195,185))]
        ys=[ty0+400,ty0+510,ty0+660,ty0+770,ty0+840]
        for (s,f,c),yy,st in zip(rows,ys,(0.25,0.4,0.6,0.8,0.9)):
            b=eout((endt-st)/0.35)
            if b>0: txt(d,(W//2,yy+int(20*(1-b))),s,f,c+(int(A*b),),'mm')
        b=eout((endt-1.1)/0.35)
        if b>0:
            f=F(64); s='mockers.shop'; w=d.textlength(s,font=f); bx=(W-w)/2-50; by=ty1+70+int(20*(1-b))
            d.rounded_rectangle((bx,by,bx+w+100,by+112),56,fill=Y+(int(255*b),)); txt(d,(W//2,by+56),s,f,INK+(int(255*b),),'mm')
    arr=np.asarray(fr.convert('RGB')).astype(np.int16)+grain
    return np.clip(arr,0,255).astype(np.uint8)
# beat, 120 bpm: 1.5 s per person = 3 beats
SR=44100; N_=int(SR*TOTAL); a=np.zeros(N_); tt=lambda x: np.arange(int(SR*x))/SR; rng=np.random.default_rng(5)
def add(s,at):
    i=int(at*SR); j=min(N_,i+len(s)); a[i:j]+=s[:j-i]
kick=np.sin(2*np.pi*(45+90*np.exp(-tt(.3)*30))*tt(.3))*np.exp(-tt(.3)*9)
clap=np.convolve(rng.normal(0,1,len(tt(.15)))*np.exp(-tt(.15)*25),np.ones(3)/3,'same')
hat=np.diff(rng.normal(0,1,len(tt(.04))),prepend=0)*np.exp(-tt(.04)*100)
whoosh=rng.normal(0,1,len(tt(.3)))*np.sin(np.linspace(0,np.pi,len(tt(.3))))**2
whoosh=np.convolve(whoosh,np.ones(20)/20,'same')
ding=(np.sin(2*np.pi*1318.5*tt(.5))+0.5*np.sin(2*np.pi*1975.5*tt(.5)))*np.exp(-tt(.5)*7)
notes=[55,65.4,49,58.3]
b=0.5
for q in range(int(TOTAL/b)):
    at=q*b
    if at>=N*STEP+0.6: break
    add(kick*0.85,at)
    if q%2: add(clap*0.3,at)
    add(hat*0.16,at); add(hat*0.1,at+b/2)
    f=notes[(q//3)%4]; add(np.sin(2*np.pi*f*tt(b*.9))*np.minimum(1,tt(b*.9)*40)*np.exp(-tt(b*.9)*2)*0.4,at)
for k in range(1,N): add(whoosh*0.22,k*STEP-0.12)
add(ding*0.35,0.05); add(ding*0.45,N*STEP)
imp=np.sin(2*np.pi*(30+180*np.exp(-tt(1.2)*6))*tt(1.2))*np.exp(-tt(1.2)*2.5); add(imp*0.8,N*STEP)
fd=np.ones(N_); fd[-int(SR*.8):]=np.linspace(1,0,int(SR*.8)); a*=fd; a=a/np.abs(a).max()*0.88
w=wave.open(f'{wd}/qbeat.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',f'{wd}/qbeat.wav',
  '-c:v','libx264','-crf','19','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
for i in range(nf): p.stdin.write(frame(i/FPS).tobytes())
p.stdin.close(); p.wait()
