import numpy as np
from PIL import Image
import sys;sys.path.insert(0,'/home/user/mockers')
from measure_placement import _lab
LIGHT={'White','CashmerePink','PistacheGreen','Offwhite','Pink'}
TEE_GC={'White':'#f2f2f2','Black':'#262626','Burgundy':'#6d2f43','AegeanBlue':'#2c5060','CashmerePink':'#e6c3bd','PistacheGreen':'#c5d6a6','DarkGreen':'#34493a','BeetrootPurple':'#2b091a','Pink':'#ffb6c1','AegeanBlue2':'#083a4f'}
# owner rules (CLAUDE.md + set_unavailable.py)
NO_DARK={'adhd','andy-the-office','fail','grumpy-owl','mood-swings','pumba','serious-lee','veganism','diet-joke'}
NO_LIGHT={'capitalism','my-therapist','paranoid','humans'}
ALL={'try-me','into-resting','wish-you-were-beer','word-filter'}
def hex2lab(h): return _lab(np.array([[int(h[i:i+2],16) for i in (1,3,5)]],float))[0]
def lowcontrast(art,col):
    a=np.array(Image.open(art).convert('RGBA')).astype(float); m=a[...,3]>200
    if not m.any(): return 1.0
    L=_lab(a[...,:3][m])[:,0]; g=hex2lab(TEE_GC[col])[0]
    return float((np.abs(L-g)<(22 if col in LIGHT else 25)).mean())
def allowed(design,col,art):
    dark=col not in LIGHT
    if design in NO_DARK and dark: return False,'owner rule: no dark'
    if design in NO_LIGHT and not dark: return False,'owner rule: no light'
    if design in ALL: return True,'all colours'
    lc=lowcontrast(art,col)
    return (lc<=0.60), f'contrast {lc:.0%}'

# owner contrast rule tightened 1 Dec (visual QA): free white text -> no light; mostly-dark ink -> no dark
EXTRA_NO_LIGHT={'andy','natural-stupidity','if-only'}
EXTRA_NO_DARK={'jomo','hope','fedup','led-zep','get-a-helmet','suckers'}
# owner 2 Dec: no yellow design on any pink garment
NO_PINK={'disappointed-but-not-surprised','im-not-judgemantal','my-therapist','old-people','stop-wars','moana-chicken','five-beers','i-choose-violance','anti-stalking','middle-fingers','word-filter','wtf','national-psychotic','funny-how','pros-cons','kill-bic','the-nicest-asshole','personality-disorder','lies','italien'}
