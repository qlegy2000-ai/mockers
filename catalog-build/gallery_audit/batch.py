"""Build one clean-up batch for hoodie/sweatshirt products: decisions + new mockups + review sheets.
usage: python3 audit/batch.py <batch_no> [overrides.json]"""
import json,sys,os,re;sys.path.insert(0,'.');sys.path.insert(0,'/home/user/mockers')
from PIL import Image,ImageDraw
from print_realism import place
from compose_v2 import LANDMARKS,FILES
from tee_build import size
from tee_art import art, MAP
import tee_rules
tee_rules.TEE_GC.update({'Purple':'#3a2440','IronGrey':'#2b2b2b','Offwhite':'#fffef4','DarkBlue':'#011124','DarkGreen':'#152A18','BeetrootPurple':'#2E0512','Black':'#121212','AegeanBlue':'#0d3241'})
tee_rules.LIGHT.add('Offwhite')
NC=json.load(open('pu/neck_centres.json'))
Q=json.load(open('audit/hs_queue.json'));plan={p['handle']:p for p in json.load(open('audit/plan2.json'))}
allm=json.load(open('audit/all_media.json'));sm=json.load(open('audit/smooth.json'));bc=json.load(open('audit/bgchroma.json'))
B=int(sys.argv[1]);ov=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
CODE={'Aegean Blue':'AegeanBlue','Iron Grey':'IronGrey','Dark Blue':'DarkBlue','Dark Green':'DarkGreen','Beetroot Purple':'BeetrootPurple'}
NAME={v:k for k,v in CODE.items()}
EXTRA={'american-idiot':('new3/p0010.png','new3/p0010.png'),'same-shit':('new3/p0012.png','new3/p0011.png')}
def rgb(p):
    im=Image.open(p)
    if im.mode=='RGBA': b=Image.new('RGB',im.size,'white');b.paste(im,mask=im.split()[-1]);return b
    return im.convert('RGB')
def artpath(d,c):
    if d in EXTRA: return EXTRA[d][1] if c=='Offwhite' else EXTRA[d][0]
    return art(d,c=='Offwhite') if d in MAP else None
def mock(d,st,col):
    c=CODE.get(col,col);ap=artpath(d,c)
    if not ap: return None,'no artwork'
    ok,why=tee_rules.allowed(d,c,ap)
    if not ok: return None,why
    a=Image.open(ap).convert('RGBA');a=a.crop(a.split()[-1].point(lambda v:255 if v>20 else 0).getbbox())
    n,cw,_=LANDMARKS[(st,c)];w=size(ap);pw=w*cw;ph=a.height*pw/a.width;a=a.resize((round(pw),round(ph)),Image.LANCZOS)
    src=f'models/{FILES[st].format(c)}' if (st,c)==('Sweatshirt','Offwhite') else f'models_clean/{FILES[st].format(c)}'
    o=f'audit/new/{d}_{st}_{c}.jpg'
    if not os.path.exists(o): place(rgb(src),a,round(NC[f"{st}|{c}"]-pw/2),round(n+0.20*cw),tone=0.98,mute=0.03,shade=1.1,weave=0.5).save(o,quality=92)
    return o,'ok'
hs=Q['products'][(B-1)*20:B*20];result=[]
for h in hs:
    p=plan[h];info=Q['info'][h];st='Hoodie' if p['type']=='Hoodie' else 'Sweatshirt'
    ms=[m for m in allm if m['pid']==p['pid']];dec={};colour_of={}
    for m in ms:
        if m['ours']:
            mm=re.match(r'.+_(Hoodie|Sweatshirt)_([A-Za-z]+)\.jpg',m['fn']);c=NAME.get(mm.group(2),mm.group(2)) if mm else None
            dec[m['mid']]='keep' if c in info['sold'] else 'remove';colour_of[m['mid']]=c;continue
        s=sm.get(m['mid'],0)
        if m['pos']==0 and s>0.95: dec[m['mid']]='cover';continue
        good=m['cols'] and m['onsale'] and (set(m['cols'])&set(info['sold'])) and s>=0.8 and bc.get(m['mid'],99)<8 and m['mid'] not in p['why']
        dec[m['mid']]='keep' if good else 'remove'
        if good: colour_of[m['mid']]=[c for c in info['order'] if c in m['cols']][0]
    dec.update({k:v for k,v in ov.get(h,{}).items() if k in dec})       # my visual overrides
    for k,v in ov.get(h,{}).items():
        if k.startswith('colour:'): colour_of[k[7:]]=v
    have={colour_of[k] for k,v in dec.items() if v=='keep' and k in colour_of}
    new={};skipped={}
    for c in info['sold']:
        if c in have: continue
        f,why=mock(p['design'],st,c)
        if f: new[c]=f
        else: skipped[c]=why
    order=[k for k,v in dec.items() if v=='cover']
    for c in info['order']:
        order+=[k for k,v in dec.items() if v=='keep' and colour_of.get(k)==c]
        if c in new: order.append('NEW:'+c)
    order+=[k for k,v in dec.items() if v=='keep' and k not in order]
    result.append(dict(handle=h,pid=p['pid'],type=st,dec=dec,new=new,skipped=skipped,order=order,colour_of=colour_of))
json.dump(result,open(f'audit/batch{B}.json','w'),indent=0)
# review sheets: 5 products per sheet
th=120
for s0 in range(0,len(result),5):
    rows=result[s0:s0+5];W=max(max(len(r['dec']),len(r['order'])) for r in rows)*th
    S=Image.new('RGB',(W,len(rows)*(2*th+44)),'white');d=ImageDraw.Draw(S);y=0
    for r in rows:
        ms={m['mid']:m for m in allm if m['pid']==r['pid']}
        d.text((2,y),f"{r['handle']}  NOW (red=remove)  skipped:{r['skipped']}",fill='black')
        for i,(k,v) in enumerate(r['dec'].items()):
            m=ms[k];f=f"audit/img/{k.split('/')[-1]}.jpg"
            im=Image.open(f).convert('RGB') if os.path.exists(f) else Image.new('RGB',(th,th),(220,220,255))
            im.thumbnail((th-4,th-4));S.paste(im,(i*th,y+14))
            col=(200,0,0) if v=='remove' else ((0,0,200) if v=='cover' else (0,150,0))
            d.rectangle((i*th,y+14,i*th+th-3,y+14+th-3),outline=col,width=3);d.text((i*th+3,y+16),str(i),fill='red')
        y2=y+th+22;d.text((2,y2-8),'AFTER (in order)',fill='black')
        for i,k in enumerate(r['order']):
            f=r['new'][k[4:]] if k.startswith('NEW:') else f"audit/img/{k.split('/')[-1]}.jpg"
            im=Image.open(f).convert('RGB') if os.path.exists(f) else Image.new('RGB',(th,th),(220,220,255))
            im.thumbnail((th-4,th-4));S.paste(im,(i*th,y2+4))
            if k.startswith('NEW:'): d.rectangle((i*th,y2+4,i*th+th-3,y2+4+th-3),outline=(0,170,0),width=3)
        y+=2*th+44
    S.save(f'audit/batch{B}_sheet{s0//5+1}.jpg',quality=82)
print('done',[(r['handle'],len(r['dec']),'->',len(r['order']),r['skipped']) for r in result])
