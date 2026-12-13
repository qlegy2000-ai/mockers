"""'Now serving' queue ad v2: the owner's real model photos (13 Dec), 3x faster (1.5 s each, site = 4.5 s),
each with category, colour, price (+ real compare-at), hook first, ONE offer (4 for the price of 3), own beat.
Usage: python3 build.py <Fredoka.ttf> <workdir> <out.mp4>"""
import sys, json, subprocess, numpy as np, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter
font, wd, out = sys.argv[1:4]
IMG='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/images'
W,H,FPS=1080,1920,30; STEP=1.5; MOVE=0.32; END=3.8
BG=(240,236,228); INK=(20,20,20); Y=(251,205,6); GREY=(120,116,108)
MONO='/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Regular.ttf'; MONOB='/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'
def F(sz,v='Bold'):
    f=ImageFont.truetype(font,sz); f.set_variation_by_name(v); return f
def M(sz,b=False): return ImageFont.truetype(MONOB if b else MONO,sz)
# owner photos: (file, name, hoodie?, colour as sold on the store, hem as fraction of figure height)
SPEC=[('127','MIDDLE FINGERS',0,'Dark Green',.71),('123',"I DON'T DO THERAPY",0,'Beetroot Purple',.72),
      ('126','INTO-RESTING',1,'Aegean Blue',.87),('125',"I'M GOING OUT!",0,'Offwhite',.45),
      ('121','SORRY PRINCESS',0,'Beetroot Purple',.71),('128','MIXED DRINKS',1,'Iron Grey',.71),
      ('124','BOOOOOBS!',0,'Black',.51),('120','INTO-RESTING',0,'Dark Blue',.63),('122','ITALIEN',1,'Purple',.67)]
TOP=330; HEM=1300; MAXW=1040
people=[]
for f,nm,hood,col,hem in SPEC:
    im=Image.open(f'{IMG}/{f}.webp').convert('RGBA'); im=im.crop(im.getchannel('A').getbbox())
    sc=(HEM-TOP)/(hem*im.height); sc=min(sc,MAXW/im.width)
    big=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
    people.append(dict(im=im,big=big,name=nm,cat='OVERSIZED HOODIE' if hood else 'OVERSIZED SWEATSHIRT',
        colour=col.upper(),price=1599 if hood else 1499,was=2150 if hood else 1999))
N=len(people)
big=[p['big'] for p in people]
def ghost(p):
    s=0.8; g=p['big'].resize((int(p['big'].width*s),int(p['big'].height*s)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(6))
    a=g.split()[3].point(lambda v:int(v*0.5)); rgb=Image.blend(g.convert('RGB'),Image.new('RGB',g.size,BG),0.4); rgb.putalpha(a); return rgb
gh=[ghost(p) for p in people]
PANEL=1400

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
        for j,off in ((2,-300),(1,-150)):
            i=k+j
            if i<N:
                g=gh[i]; x=W//2+off-g.width//2+int((1-mv)*150); fr.alpha_composite(g,(x,TOP+40))
        if k>0 and mv<1:
            o=big[k-1]; fr.alpha_composite(o,(W//2-o.width//2+int(mv*W*0.95),TOP))
        m=big[k]; s=0.9+0.1*mv
        mm=m if s>=1 else m.resize((int(m.width*s),int(m.height*s)),Image.LANCZOS)
        x=W//2-mm.width//2+int((1-mv)*-150); fr.alpha_composite(mm,(x,TOP+int((1-s)*400)))
    d=ImageDraw.Draw(fr)
    # header
    txt(d,(60,70),'NOW SERVING  ·  WINTER DROP  ·  UNTIL 31 DEC',M(26),GREY)
    if t<2.2:
        a=1 if t<1.9 else 1-(t-1.9)/0.3; A=int(255*a)
        txt(d,(60,118),'Unsolicited opinions.',F(72),INK+(A,))
        s2='Now in fleece.'; f2=F(72); w2=d.textlength(s2,font=f2)
        d.rounded_rectangle((52,200,60+w2+16,286),14,fill=Y+(A,)); txt(d,(68,201),s2,f2,INK+(A,))
    else:
        txt(d,(60,118),'Say less. Wear it.',F(64),INK)
    if endt<0:
        p=people[k]; ia=eout((lt-0.1)/0.3) if k>0 else eout(lt/0.3)
        # solid info panel hides the photo crop
        d.rectangle((0,PANEL,W,H),fill=BG)
        sh=Image.new('RGBA',(W,40),(0,0,0,0)); ImageDraw.Draw(sh).rectangle((0,20,W,40),fill=(0,0,0,40))
        fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)),(0,PANEL-40)); d=ImageDraw.Draw(fr)
        d.rectangle((0,PANEL,W,H),fill=BG)
        # offer chip, always the same single offer
        cf=M(24,True); cs='4 FOR THE PRICE OF 3'; cw=d.textlength(cs,font=cf)
        d.rounded_rectangle((W-60-cw-36,PANEL+30,W-60,PANEL+76),23,fill=Y); txt(d,(W-60-cw/2-18,PANEL+53),cs,cf,INK,'mm')
        d.rounded_rectangle((60,PANEL+33,262,PANEL+73),6,fill=INK); txt(d,(161,PANEL+53),'NOW SERVING',M(22,True),Y,'mm')
        A=int(255*ia); dy=int(18*(1-ia)); y=PANEL+110+dy
        txt(d,(60,y+18),'No.',F(44,'SemiBold'),INK+(A,)); txt(d,(140,y-8),f'{k+1:02d}',F(120),INK+(A,))
        nf=F(60 if len(p['name'])<16 else 48); txt(d,(330,y+(14 if len(p['name'])<16 else 22)),p['name'],nf,INK+(A,))
        txt(d,(332,y+100),p['cat'],M(28,True),INK+(A,))
        txt(d,(332,y+140),p['colour'],M(28),GREY+(A,))
        pf=F(58); ps=f"LE {p['price']:,}"; txt(d,(330,y+185),ps,pf,INK+(A,))
        wx=330+d.textlength(ps,font=pf)+24; ws=f"LE {p['was']:,}"; wf=F(40,'Medium')
        txt(d,(wx,y+203),ws,wf,GREY+(A,)); ww=d.textlength(ws,font=wf); d.line((wx,y+229,wx+ww,y+229),fill=GREY+(A,),width=3)
        # progress
        y0=H-95; d.line((60,y0,W-60,y0),fill=(215,210,200),width=4)
        d.line((60,y0,60+(W-120)*(k+min(1,lt/STEP))/N,y0),fill=INK,width=4)
    else:
        a=eout(endt/0.45); dy=int(80*(1-a)); A=int(255*a)
        tx0,ty0,tx1,ty1=90,430+dy,W-90,1330+dy; cut=ty0+300
        d.rounded_rectangle((tx0,ty0,tx1,ty1),36,fill=INK+(A,))
        for cx in (tx0,tx1): d.ellipse((cx-34,cut-34,cx+34,cut+34),fill=BG)
        for x in range(tx0+60,tx1-60,34): d.line((x,cut,x+16,cut),fill=(80,80,80,A),width=3)
        txt(d,(W//2,ty0+80),'YOUR NUMBER IS UP',M(30,True),Y+(A,),'mm')
        txt(d,(W//2,ty0+185),'MOCKERS',F(150),Y+(A,),'mm')
        rows=[('4 FOR THE',F(96),(245,238,220)),('PRICE OF 3',F(118),Y),
              ('Oversized hoodies & sweatshirts',F(46,'SemiBold'),(245,238,220)),('Mix any designs · until 31 Dec',F(42,'Medium'),(200,195,185))]
        ys=[cut+120,cut+245,cut+390,cut+460]
        for (s,f,c),yy,st in zip(rows,ys,(0.25,0.4,0.65,0.8)):
            b=eout((endt-st)/0.35)
            if b>0: txt(d,(W//2,yy+int(20*(1-b))),s,f,c+(int(A*b),),'mm')
        b=eout((endt-1.0)/0.35)
        if b>0:
            txt(d,(W//2,ty1+70+int(20*(1-b))),'Free delivery · Cash on delivery',F(42,'Medium'),GREY+(int(255*b),),'mm')
            f=F(64); s='mockers.shop'; w=d.textlength(s,font=f); bx=(W-w)/2-50; by=ty1+130+int(20*(1-b))
            d.rounded_rectangle((bx,by,bx+w+100,by+112),56,fill=Y+(int(255*b),)); txt(d,(W//2,by+56),s,f,INK+(int(255*b),),'mm')
    arr=np.asarray(fr.convert('RGB')).astype(np.int16)+grain
    return np.clip(arr,0,255).astype(np.uint8)
import os
if os.environ.get('PREVIEW'):
    ts=[float(x) for x in os.environ['PREVIEW'].split(',')]; ims=[Image.fromarray(frame(x)).resize((360,640)) for x in ts]
    sh=Image.new('RGB',(360*len(ims),640));[sh.paste(im,(i*360,0)) for i,im in enumerate(ims)]; sh.save(out); sys.exit()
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
