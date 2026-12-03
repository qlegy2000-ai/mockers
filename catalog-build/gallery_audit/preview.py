import json,sys;sys.path.insert(0,'.');sys.path.insert(0,'/home/user/mockers')
from PIL import Image,ImageDraw
plan={p['handle']:p for p in json.load(open('audit/plan2.json'))};allm=json.load(open('audit/all_media.json'))
th=140
for h in sys.argv[1:]:
    p=plan[h];ms=[m for m in allm if m['pid']==p['pid']]
    CODE={'Aegean Blue':'AegeanBlue','Iron Grey':'IronGrey','Dark Blue':'DarkBlue','Dark Green':'DarkGreen','Beetroot Purple':'BeetrootPurple'}
    st='Hoodie' if p['type']=='Hoodie' else 'Sweatshirt'
    new=[f"audit/new/{p['design']}_{st}_{CODE.get(c,c)}.jpg" for c in p['need']]
    before=[(f"audit/img/{m['mid'].split('/')[-1]}.jpg" if not m['ours'] else None,p['why'].get(m['mid']),m) for m in ms]
    after=[b for b in before if not b[1]]
    n=max(len(before),len(after)+len(new))
    S=Image.new('RGB',(n*th,2*th+70),'white');d=ImageDraw.Draw(S)
    d.text((4,2),f'{h}: NOW {len(before)} photos  (red = remove, reason under photo)',fill='black')
    for i,(f,why,m) in enumerate(before):
        if f: im=Image.open(f).convert('RGB');im.thumbnail((th,th-14));S.paste(im,(i*th,16))
        if why: d.rectangle((i*th,16,i*th+th-2,th+2),outline='red',width=4);d.text((i*th+2,th+4),why,fill='red')
    y=th+36;d.text((4,y-14),f'AFTER: {len(after)+len(new)} photos  (green = new studio mockups)',fill='black')
    for i,(f,_,m) in enumerate(after):
        if f: im=Image.open(f).convert('RGB');im.thumbnail((th,th-4));S.paste(im,(i*th,y))
    import os
    for j,f in enumerate(new):
        if not os.path.exists(f): continue
        im=Image.open(f).convert('RGB');im.thumbnail((th,th-4));x=(len(after)+j)*th;S.paste(im,(x,y));d.rectangle((x,y,x+th-2,y+th-4),outline=(0,170,0),width=4)
    S.save(f'audit/prev2_{h}.jpg',quality=85)
