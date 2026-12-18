"""Peel-reveal ads batch 2 (owner 18 Dec): retouch (denoise, black depth, contrast, sharpen) + 1080x1920,
clip 0..CLIP, 2.8 s end card (MOCKERS / ONE offer 4 FOR THE PRICE OF 3 / mockers.shop), a different original
comedy track per video (music2.py) with its hit on the reveal.  Usage: python3 build2.py <id|all>"""
import sys, subprocess, os, json
from PIL import Image, ImageDraw, ImageFont
U='/root/.claude/uploads/dd0bf87d-ebca-5fbf-842c-46ca251c415d/'
WD='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/peel2/work'
FONT='/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/adv/fredoka700.ttf'
here=os.path.dirname(os.path.abspath(__file__)); os.makedirs(f'{here}/out2',exist_ok=True)
V=[ # name, src, reveal, clip_end, music style, retouch profile, pre-crop
 ('same-shit_sw_black','bc6266b8-141426',6.75,9.5,'spy','black',None),
 ('illegal_sw_beetroot','e19d96a8-141410',5.25,8.0,'funk','dark',None),
 ('booooobs_sw_darkblue','7a3aef95-136043',4.75,7.5,'circus','dark',None),
 ('therapist_tee_blue','3d49a0dc-135036',4.5,7.3,'lounge','dark',None),
 ('process_tee_white','fd11753b-133410',3.8,6.6,'chiptune','light','crop=810:1440'),
 ('send-help_tee_white','8cb14b90-126250',6.2,9.0,'kazooparty','light',None),
 ('comma-sutra_tee_black','922df017-120828',3.55,6.4,'ragtime','black',None),
 ('friendly-wife_tee_black','37cd6c1b-115445',4.55,7.3,'marching','black',None),
 ('try-me_sw_white','de2e416b-113295',2.45,5.3,'hoedown','lightlow',None),
 ('must-be-ai_tee_red','ec094c0e-95052',8.05,10.8,'sneaky','dark',None),
]
W,H,FPS=1080,1920,30; END=2.8
Y=(251,205,6); CREAM=(245,238,220); INK=(18,18,18); BG=(18,18,18)
SC="scale=1080:1920:flags=lanczos"
RT={'dark':  f"hqdn3d=3:2:8:6,{SC},nlmeans=s=1.6:p=3:r=7,eq=contrast=1.07:saturation=1.12:gamma=1.03,cas=0.5",
    'black': f"hqdn3d=3:2:8:6,{SC},nlmeans=s=1.8:p=3:r=7,curves=all='0/0 0.10/0.065 0.5/0.52 1/1',eq=contrast=1.06:saturation=1.10,cas=0.5",
    'light': f"hqdn3d=2:1.5:5:4,{SC},nlmeans=s=1.2:p=3:r=7,eq=contrast=1.05:saturation=1.08:brightness=0.012,cas=0.45",
    'lightlow': f"hqdn3d=4:3:9:7,{SC},nlmeans=s=2.2:p=3:r=7,eq=contrast=1.06:saturation=1.10:brightness=0.012,cas=0.6"}
F=lambda s: ImageFont.truetype(FONT,s); ease=lambda x: 1-(1-max(0,min(1,x)))**3
def endcard(last,out,tee=False):
    base=Image.open(last).convert('RGB'); SCL=0.52; CY=250
    l1,l2=(('FREE DELIVERY','cash on delivery  •  all over Egypt') if tee else ('4 FOR THE PRICE OF 3','hoodies & sweatshirts  •  until 31 Dec'))
    items=[('MOCKERS',F(150),Y,80,0.3),(l1,F(78),Y,1300,0.5),(l2,F(44),CREAM,1405,0.7)]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(int(END*FPS)):
        t=i/FPS; k=ease(t/0.5); sc=1-(1-SCL)*k; cw,ch=int(W*sc),int(H*sc); cx=(W-cw)//2; cy=int(CY*k)
        fr=Image.new('RGB',(W,H),BG); m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),int(36*k),fill=255)
        fr.paste(base.resize((cw,ch),Image.LANCZOS),(cx,cy),m)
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
def build(v):
    name,src,R,CLIP,style,prof,crop=v; w=f'{WD}/{name}'; os.makedirs(w,exist_ok=True); TOT=CLIP+END
    vf=(crop+',' if crop else '')+RT[prof]+f',fps={FPS},format=yuv420p,setsar=1'
    if not os.path.exists(f'{w}/clip.mp4'): subprocess.run(['ffmpeg','-v','error','-y','-i',U+src+'.mp4','-t',str(CLIP),'-an','-vf',vf,'-c:v','libx264','-crf','16','-preset','medium',f'{w}/clip.mp4'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-sseof','-0.1','-i',f'{w}/clip.mp4','-frames:v','1','-update','1',f'{w}/last.png'],check=True)
    endcard(f'{w}/last.png',f'{w}/end.mp4',tee='_tee_' in name)
    subprocess.run(['python3',f'{here}/music2.py',style,str(R),str(TOT),f'{w}/music.wav'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{w}/clip.mp4','-i',f'{w}/end.mp4','-i',f'{w}/music.wav','-filter_complex',
      '[0:v][1:v]concat=n=2:v=1:a=0[v]','-map','[v]','-map','2:a','-c:v','libx264','-crf','19','-preset','slow','-pix_fmt','yuv420p',
      '-c:a','aac','-b:a','160k','-t',str(TOT),'-movflags','+faststart',f'{here}/out2/{name}.mp4'],check=True)
    print('done',name,round(TOT,1),'s',style,flush=True)
if __name__=='__main__':
  sel=sys.argv[1]
  for v in V:
    if sel=='all' or sel==v[0]: build(v)
