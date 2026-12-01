import sys,json,os;sys.path.insert(0,'/home/user/mockers');sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image,ImageDraw
import tee_rules
from compose_v2 import compose as rf_compose
LM=json.load(open('hp/landmarks.json'))
HPC={'White':'#f2f2f2','Black':'#232323','DarkGreen':'#34493a','Burgundy':'#47262f','BeetrootPurple':'#2b091a','Pink':'#ffb6c1','AegeanBlue':'#083a4f'}
FIT={'heavy':['White','Black','DarkGreen','Burgundy','BeetrootPurple'],'light':['White','Black','Burgundy','Pink','AegeanBlue'],'regular':['White','Black','AegeanBlue','Burgundy']}
def size(art):
    a=Image.open(art);bb=a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox();asp=(bb[3]-bb[1])/(bb[2]-bb[0])
    return min(0.34,(0.075/asp)**0.5)
def hp_compose(art,model,col,out,w,top=0.20):
    neck,cw,cx=LM[model]
    base=Image.open(f'hp/col/{model}_{col}.png').convert('RGBA')
    a=Image.open(art).convert('RGBA');a=a.crop(a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox())
    pw=w*cw;ph=a.height*pw/a.width;a=a.resize((round(pw),round(ph)),Image.LANCZOS)
    base.alpha_composite(a,(round(cx-pw/2),round(neck+top*cw)));base.convert('RGB').save(out,quality=92);return out
def check(design,col,art,fit):
    tee_rules.TEE_GC.update(HPC if fit!='regular' else {})
    return tee_rules.allowed(design,col,art)
def build(design,art_dark,art_light,fit,male,female,outdir='teeb'):
    """art_dark = artwork for dark garments, art_light for light garments"""
    res=[]
    for col in FIT[fit]:
        art=art_light if col in tee_rules.LIGHT else art_dark
        ok,why=check(design,col,art,fit)
        if not ok: res.append((col,None,why));continue
        for g,mdl in (('M',male),('F',female)):
            f=f'{outdir}/{design}_{fit}_{col}_{g}.jpg'
            if fit=='regular': rf_compose(art,'RegularFit' if g=='M' else 'RegularFitF',col,'rfm',f,size(art),0.20)
            else: hp_compose(art,mdl,col,f,size(art))
            res.append((col,f,why))
    return res
