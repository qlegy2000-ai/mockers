import sys,os,json;sys.path.insert(0,'/home/user/mockers')
import numpy as np
from PIL import Image
from measure_placement import _lab
# design -> deck page (art26), or (dark-garment page, light-garment page)
MAP={'adhd':4,'i-choose-violance':5,'andy':10,'anti-stalking':11,'anxiety':12,'breaking-sad':13,'c-o-d':14,'capitalism':15,
'comma-sutra':16,'crocs':17,'dear-music':18,'devil-inside':19,'diet-joke':20,'disappointed-but-not-surprised':21,'divers-evolution':22,
'drunkin':23,'andy-the-office':24,'eww-earth':26,'fail':27,'fedup':28,'five-beers':29,'funny-how':30,'get-a-helmet':31,'grumpy-owl':32,
'hang-on':33,'hope':34,'humans':36,'i-love-your-personality':37,'see-right-through-you':38,'if-only':39,'illegal':40,'into-resting':('IR',41),
'italien':42,'jomo':43,'im-not-judgemantal':45,'kill-bic':46,'led-zep':47,'lies':48,'middle-fingers':49,'millennials':(50,51),
'mixed-up':(54,52),'moana-chicken':55,'mommy-issues':56,'mood-swings':57,'must-be-ai':58,'my-therapist':59,'national-psychotic':61,
'natural-stupidity':62,'need-weed':63,'the-nicest-asshole':(65,64),'nudism':66,'old-people':67,'palestine':68,'paranoid':69,
'personality-disorder':70,'pros-cons':73,'pumba':74,'reality-called':75,'rock-paper-liquor':77,'rolex':78,'serious-lee':80,'shit':81,
'sorry-princess':82,'stoned':84,'stop-wars':85,'stranger-shit':86,'suckers':87,'telefreak':88,'tequla':89,'the-rolling-eyes':90,
'trans-parent':91,'trust-the-process':92,'try-me':'TM','uncle-wes':94,'veganism':96,'wish-you-were-beer':97,'word-filter':98,'wtf':99}
SPECIAL={'IR':'ir/art_dark.png','TM':'tm/tryme_art.png'}
def clean(n):
    if n in SPECIAL: return SPECIAL[n]
    out=f'artT/p{n:03d}.png'
    if os.path.exists(out): return out
    im=Image.open(f'art26/p{n:03d}.png').convert('RGBA'); a=np.array(im).astype(float); al=a[...,3]
    if al[[0,-1],:].mean()>200 and al[:,[0,-1]].mean()>200:
        bgrgb=np.median(np.concatenate([a[0,:,:3],a[-1,:,:3],a[:,0,:3],a[:,-1,:3]]),0)
        lab=_lab(a[...,:3]); bg=_lab(bgrgb[None,None,:])[0,0]
        dist=np.linalg.norm(lab-bg,axis=-1)
        alpha=np.clip((dist-10)/28,0,1)           # global: also clears page colour inside letter holes
        safe=np.maximum(alpha,1e-3)[...,None]
        a[...,:3]=np.clip((a[...,:3]-(1-alpha[...,None])*bgrgb)/safe,0,255); a[...,3]=al*alpha
    Image.fromarray(a.astype(np.uint8)).save(out); return out
def art(design,light):
    m=MAP[design]
    if isinstance(m,tuple): m=m[1] if light else m[0]
    return clean(m)
if __name__=='__main__':
    from PIL import ImageDraw
    tiles=[]
    for d in MAP:
        for lt in ([False,True] if isinstance(MAP[d],tuple) else [False]):
            f=art(d,lt); a=Image.open(f).convert('RGBA'); a=a.crop(a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox()); a.thumbnail((230,150))
            t=Image.new('RGBA',(240,180),(128,128,128,255)); t.alpha_composite(a,((240-a.width)//2,25)); ImageDraw.Draw(t).text((3,3),d[:28],fill='yellow'); tiles.append(t)
    n=10; s=Image.new('RGB',(2400,180*((len(tiles)+9)//10)))
    for i,t in enumerate(tiles): s.paste(t.convert('RGB'),((i%n)*240,(i//n)*180))
    s.save('artT/sheet.jpg',quality=85); print(len(tiles))
