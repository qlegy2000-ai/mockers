import json,re
from collections import Counter,defaultdict
s=json.load(open('audit/smooth.json'));allm=json.load(open('audit/all_media.json'))
ALLOWED={'Hoodie':{'Black','Purple','Aegean Blue','Iron Grey','Offwhite'},'Sweatshirt':{'Black','Dark Blue','Dark Green','Beetroot Purple','Offwhite'},
 'Regular Fit T-Shirt':{'Black','White','Aegean Blue','Burgundy'},'Oversized Heavy Premium':{'White','Black','Dark Green','Royal Dark Green','Burgundy','Beetroot Purple'},'Oversized Light-Soft':{'White','Black','Burgundy','Pink','Aegean Blue'}}
GW={'Hoodie':['hoodie'],'Sweatshirt':['sweat'],'Regular Fit T-Shirt':['regular','tshirt','t-shirt','tee'],'Oversized Heavy Premium':['oversized','heavy','tshirt','t-shirt','tee'],'Oversized Light-Soft':['oversized','light','soft','tshirt','t-shirt','tee']}
ALLW={'hoodie','sweat','sweatshirt','oversized','regular','tshirt','t-shirt','tee','heavy'}
COLW={'pink':'Pink','cashmere':'Cashmere Pink','pistache':'Pistache Green','beige':'Beige Cafe','earth':'Earth Green','brown':'Brown','red':'Red','yellow':'Yellow','lightblue':'Light Blue','light_blue':'Light Blue','navy':'Navy','dark_green':'Dark Green','darkgreen':'Dark Green','green':'Green','purple':'Purple','beetroot':'Beetroot Purple','burgundy':'Burgundy','white':'White','offwhite':'Offwhite','off_white':'Offwhite','black':'Black','grey':'Grey','iron':'Iron Grey','aegean':'Aegean Blue','dark_blue':'Dark Blue','darkblue':'Dark Blue'}
def tokens(fn): return fn.lower().split('?')[0]
def fn_garment(fn,t):
    f=tokens(fn); hits={w for w in ALLW if w in f}
    if not hits: return None
    own=any(w in f for w in GW[t])
    if t=='Hoodie': return 'own' if 'hoodie' in f else ('other' if ({'sweat','tshirt','t-shirt','tee','regular'}&hits or 'oversized' in f) else None)
    if t=='Sweatshirt': return 'own' if 'sweat' in f else ('other' if ({'hoodie','tshirt','t-shirt','tee','regular'}&hits or 'oversized' in f) else None)
    if {'hoodie','sweat'}&hits and not ({'tshirt','t-shirt','tee'}&hits): return 'other'
    if t=='Regular Fit T-Shirt' and 'oversized' in f: return 'other'
    if t!='Regular Fit T-Shirt' and 'regular' in f: return 'other'
    return 'own'
def fn_colour(fn):
    f=tokens(fn).replace('-','_')
    for k in sorted(COLW,key=len,reverse=True):
        if k in f: return COLW[k]
    return None
plan=defaultdict(lambda:{'remove':[], 'reason':{}})
cnt=Counter()
byp=defaultdict(list)
for x in allm: byp[x['pid']].append(x)
out=[]
for pid,ms in byp.items():
    t=ms[0]['type'];rm=[];why={}
    for m in ms:
        if m['ours'] or not m['url']: continue
        sm=s.get(m['mid'],1.0); g=fn_garment(m['fn'],t); col=fn_colour(m['fn'])
        if m['pos']==0 and sm>0.95: continue                       # cover card
        r=None
        if g=='other': r='other garment'
        elif m['cols'] and not (set(m['cols'])&ALLOWED[t] and m['onsale']): r='colour not sold'
        elif not m['cols'] and col and col not in ALLOWED[t] and col not in ('White','Grey','Green'): r='colour not sold'
        elif sm<0.55: r='street/lifestyle'
        if r: rm.append(m['mid']);why[m['mid']]=r;cnt[r]+=1
    sold=set();[sold.update(m['cols']) for m in ms if m['onsale']];sold&=ALLOWED[t]
    covered=set();[covered.update(m['cols']) for m in ms if m['cols'] and m['mid'] not in rm]
    out.append(dict(pid=pid,handle=ms[0]['handle'],type=t,design=ms[0]['design'],remove=rm,why=why,need=sorted(sold-covered),before=len(ms)))
print(cnt, 'products changed',sum(1 for p in out if p['remove'] or p['need']),'new mockups',sum(len(p['need']) for p in out))
json.dump(out,open('audit/plan2.json','w'),indent=0)
