import json, re, os, collections
from PIL import Image, ImageDraw, ImageFont
ps = json.load(open('products.json'))
ORDER = ['hoodie','sweatshirt','oversized-heavy-premium-tshirt','oversized-light-soft-tshirt','regular-fit-t-shirt']
SHORT = dict(zip(ORDER, ['HD','SW','HV','LS','RF']))
D = collections.defaultdict(dict)
for p in ps:
    m = re.search(r'-(' + '|'.join(ORDER) + r')$', p['handle'])
    D[p['handle'][:m.start()]][m.group(1)] = p
os.makedirs('sheets', exist_ok=True)
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
except: F = ImageFont.load_default()
TH = 230; TW = 160; LBL = 34
idx = {}
for n, (design, g) in enumerate(sorted(D.items())):
    rows = [g[k] for k in ORDER if k in g]
    PER=10
    nl=sum((len(p['media']['nodes'])+PER-1)//PER or 1 for p in rows)
    W = 70 + PER * (TW + 4); H = nl * (TH + LBL + 6) + 30
    s = Image.new('RGB', (W, H), (235, 235, 235)); d = ImageDraw.Draw(s)
    d.text((6, 6), f"{n:03d} {design}", fill=(0, 0, 0), font=F)
    y = 30
    for p in rows:
        k = re.search(r'-(' + '|'.join(ORDER) + r')$', p['handle']).group(1)
        d.text((6, y + TH // 2), SHORT[k], fill=(200, 0, 0), font=F)
        mid2col = {}
        for col, v in p['colours'].items():
            for mid in v['media']: mid2col.setdefault(mid, []).append(col + ('' if v['sale'] else '(off)'))
        for i, m in enumerate(p['media']['nodes']):
            f = 'th/' + m['id'].split('/')[-1] + '.jpg'
            if i and i % PER == 0: y += TH + LBL + 6
            x = 70 + (i % PER) * (TW + 4)
            try:
                im = Image.open(f).convert('RGB'); im.thumbnail((TW, TH)); s.paste(im, (x + (TW - im.width) // 2, y))
            except Exception: d.text((x, y), 'ERR', fill=(255, 0, 0), font=F)
            lab = ','.join(c.replace(' ', '')[:8] for c in mid2col.get(m['id'], [])) or '-'
            d.text((x, y + TH + 1), f"{i+1} {lab}"[:22], fill=(0, 0, 120), font=F)
            idx[f"{n:03d}/{SHORT[k]}/{i+1}"] = {"handle": p['handle'], "pid": p['id'], "media": m['id'], "url": m['image']['url'], "linked": mid2col.get(m['id'], [])}
        y += TH + LBL + 6
    s.save(f'sheets/{n:03d}_{design[:30]}.jpg', quality=80)
json.dump(idx, open('index.json', 'w'))
print(len(D), 'designs')
for k,g in sorted(D.items()): 
    miss=[SHORT[o] for o in ORDER if o not in g]
    if miss: print('missing lines', k, miss)
