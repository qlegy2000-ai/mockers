"""H creative tests: 3 DIFFERENT art templates on the retouched peel clips (owner 20 Dec: diversify templates).
T1 meme = white caption bar on top (native meme look), clip below, bar flips to the offer at the end.
T2 kinetic = big Fredoka yellow words popping word by word over full-bleed clip, offer words at the end.
T3 chat = dark chat screen setup (bubbles) -> peel reveal -> chat bubble with the offer over a frozen frame.
Usage: python3 make.py <id|all>"""
import sys, subprocess, numpy as np, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad'
WK=S+'/peel2/work'; OUT=os.path.dirname(os.path.abspath(__file__))+'/out'; os.makedirs(OUT,exist_ok=True)
FR=S+'/adv/fredoka700.ttf'; FR6=S+'/adv/fredoka600.ttf'
MEME='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
W,H,FPS=1080,1920,30; Y=(251,205,6); OFF_SW='4 for the price of 3'; OFF_TEE='Free delivery + cash on delivery'
J=[ # id, clip, reveal(s), template, kind, texts
 ('t1_therapist','therapist_tee_blue',4.5,'meme','tee',['When your ex asks if you\'ve moved on']),
 ('t1_mustbeai','must-be-ai_tee_red',8.05,'meme','tee',['Me reading my friend\'s "heartfelt" 6-paragraph text']),
 ('t2_sameshit','same-shit_sw_black',6.75,'kinetic','sw',['New','year.','New','me?']),
 ('t2_tryme','try-me_sw_white',2.45,'kinetic','sw',[]),  # owner 20 Dec: no yellow captions on the clip
 ('t3_illegal','illegal_sw_beetroot',5.25,'chat','sw',['what do you want for your birthday?','honestly?','go on then']),
 ('t3_process','process_tee_white',3.8,'chat','tee',['how\'s the 5-year plan going?','trusting the process','go on then']),
]
F=lambda p,s: ImageFont.truetype(p,s)
ease=lambda x: 1-(1-max(0.,min(1.,x)))**3
def frames(clip):
    p=subprocess.run(['ffmpeg','-v','error','-i',clip,'-vf',f'scale={W}:{H},fps={FPS}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8).reshape(-1,H,W,3)
def wrap(d,t,font,maxw):
    out=[];cur=''
    for w in t.split():
        n=(cur+' '+w).strip()
        if d.textlength(n,font=font)<=maxw: cur=n
        else: out.append(cur); cur=w
    out.append(cur); return out
def ctext(d,lines,font,y,fill,gap=1.18,stroke=0,sf=None):
    for i,l in enumerate(lines):
        tw=d.textlength(l,font=font); d.text(((W-tw)/2,y+i*font.size*gap),l,font=font,fill=fill,stroke_width=stroke,stroke_fill=sf)
def logo(d,y,fill):
    f=F(FR,46); t='MOCKERS'; d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)

def meme(fr,rev,kind,txt,t):
    n=len(fr); i=min(int(t*FPS),n-1); c=Image.fromarray(fr[i])
    bar=600; img=Image.new('RGB',(W,H),'white')
    crop=c.crop((0,int(H*0.12),W,int(H*0.12)+H-bar)); img.paste(crop,(0,bar))
    d=ImageDraw.Draw(img); end=t>=n/FPS
    f=F(MEME,82)
    if not end:
        L=wrap(d,txt[0],f,W-120); y=(bar-len(L)*f.size*1.2)/2; ctext(d,L,f,y,(10,10,10),1.2)
    else:
        L=[(OFF_SW if kind=='sw' else OFF_TEE)]; f2=F(MEME,70); y=170; ctext(d,wrap(d,L[0],f2,W-120),f2,y,(10,10,10),1.2)
        f3=F(SANS,40); s='mockers.shop · until 31 Dec' if kind=='sw' else 'mockers.shop · all over Egypt'
        d.text(((W-d.textlength(s,font=f3))/2,bar-110),s,font=f3,fill=(90,90,90))
    return img

def kinetic(fr,rev,kind,words,t):
    n=len(fr); i=min(int(t*FPS),n-1); img=Image.fromarray(fr[i]).convert('RGB')
    end=t>=n/FPS
    if end: img=img.filter(ImageFilter.GaussianBlur(14)); img=Image.blend(img,Image.new('RGB',(W,H),(0,0,0)),0.45)
    d=ImageDraw.Draw(img)
    def pop(word,t0,y,size,fill=Y):
        k=ease((t-t0)/0.18)
        if k<=0: return
        s=int(size*(0.6+0.4*k)) if k<1 else size; f=F(FR,s)
        tw=d.textlength(word,font=f); d.text(((W-tw)/2,y-s/2),word,font=f,fill=fill,stroke_width=8,stroke_fill=(15,15,15))
    if not end:
        if not words: pass
        elif t<rev:  # setup words, evenly before the reveal
            step=min(0.55,(rev-0.6)/len(words))
            for k,w in enumerate(words): pop(w,0.25+k*step,1180+k*135,135)
        else:      # punchline after the reveal
            pop('Same' if words[0]=='New' else 'Try.',rev+0.1,1250,170); pop('shit.' if words[0]=='New' else 'Me.',rev+0.45,1440,170)
    else:
        te=t-n/FPS
        ws=['4 FOR','THE PRICE','OF 3'] if kind=='sw' else ['FREE','DELIVERY']
        for k,w in enumerate(ws): pop(w,k*0.22,640+k*190,170)
        f=F(FR6,52); s='hoodies & sweatshirts · until 31 Dec' if kind=='sw' else 'cash on delivery · all over Egypt'
        if te>0.8: d.text(((W-d.textlength(s,font=f))/2,1260),s,font=f,fill='white')
        if te>1.0: logo(d,1500,Y)
    return img

def bubble(d,text,y,me,f,alpha=1):
    pad=34; tw=min(d.textlength(text,font=f),700); L=wrap(d,text,f,700); h=len(L)*f.size*1.25+pad*1.4
    bw=max(d.textlength(l,font=f) for l in L)+pad*2
    x=W-60-bw if me else 60; col=(10,132,255) if me else (58,58,60)
    d.rounded_rectangle((x,y,x+bw,y+h),radius=44,fill=col)
    for k,l in enumerate(L): d.text((x+pad,y+pad*0.7+k*f.size*1.25),l,font=f,fill='white')
    return y+h+26
def chat(fr,rev,kind,msgs,t):
    n=len(fr); i=min(int(t*FPS),n-1); SET=2.6
    f=F(SANS,58)
    if t<SET:   # chat screen, clip shown very dark behind
        img=Image.fromarray(fr[0]).filter(ImageFilter.GaussianBlur(30)); img=Image.blend(img,Image.new('RGB',(W,H),(0,0,0)),0.82)
        d=ImageDraw.Draw(img); d.text((60,150),'‹',font=F(SANS,80),fill=(10,132,255))
        nm='bestie 🫠' if 'illegal' in str(msgs) else 'mum'; nm='bestie' if msgs[0].startswith('what') else 'mum'
        fN=F(MEME,46); d.text(((W-d.textlength(nm,font=fN))/2,170),nm,font=fN,fill='white')
        y=520
        for k,m in enumerate(msgs[:2]):
            if t>=0.3+k*0.9: y=bubble(d,m,y,k%2==1,f)
        return img
    tc=t-SET+0.0   # clip time, starts slightly before reveal setup
    j=min(int(tc*FPS),n-1); img=Image.fromarray(fr[j]); d=ImageDraw.Draw(img)
    if tc<0.6: bubble(d,msgs[2],1500,True,f)   # "show me" carries into the clip
    if tc>=n/FPS:   # end: frozen last frame + offer bubble
        img=Image.fromarray(fr[-1]).filter(ImageFilter.GaussianBlur(10)); img=Image.blend(img,Image.new('RGB',(W,H),(0,0,0)),0.4); d=ImageDraw.Draw(img)
        te=tc-n/FPS; y=640
        y=bubble(d,'ok where do I get this',y,False,f) if te>0.1 else y
        if te>0.7: y=bubble(d,('mockers.shop · 4 hoodies/sweatshirts for the price of 3' if kind=='sw' else 'mockers.shop · free delivery + cash on delivery'),y,True,f)
        if te>1.3: logo(d,1560,Y)
    return img

def build(j):
    jid,cl,rev,tpl,kind,txt=j; fr=frames(f'{WK}/{cl}/clip.mp4'); n=len(fr)
    END=3.0; pre=2.6 if tpl=='chat' else 0; dur=pre+n/FPS+END
    raw=f'{OUT}/{jid}_v.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',raw],stdin=subprocess.PIPE)
    fn={'meme':meme,'kinetic':kinetic,'chat':chat}[tpl]
    for k in range(int(dur*FPS)):
        p.stdin.write(np.asarray(fn(fr,rev,kind,txt,k/FPS).convert('RGB')).tobytes())
    p.stdin.close(); p.wait()
    mus=f'{WK}/{cl}/music3.wav'   # themed track from music3 (hit on the reveal); shift by pre for chat
    af=f"adelay={int(pre*1000)}|{int(pre*1000)},apad,atrim=0:{dur},afade=t=out:st={dur-0.6}:d=0.6"
    subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-i',mus,'-filter_complex',f'[1:a]{af}[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{OUT}/{jid}.mp4'],check=True)
    os.remove(raw); print(jid,round(dur,1),'s')
for j in J:
    if sys.argv[1] in ('all',j[0]): build(j)
