#!/usr/bin/env python3
"""Redo 1 Dec tee images on one or more products (owner OK 9 Dec).
Per product:
  - colour added on 1 Dec (<handle>_<Colour>_M/F.jpg) and ON SALE  -> M image replaced by new mockup (same position,
    same variant links), F duplicate deleted
  - colour added on 1 Dec and OFF SALE                              -> M + F deleted
  - owner's own image linked only to OFF-SALE colours               -> deleted (copy kept)
Every deleted image is downloaded first to creatives/tee-redo/deleted_from_store/<handle>/.
  SHOP=... TOKEN=proxy-injected python3 tee_redo.py <newdir> <product_id> [...] [--run]
New mockups: <newdir>/<handle>__<ColourCode>.jpg (ColourCode as in the old file names, e.g. AegeanBlue)."""
import os, re, sys, json, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_upload_file import gql
import replace_media_lib as RM
RUN = "--run" in sys.argv
KEEP_OWN = "--keep-own" in sys.argv
args = [a for a in sys.argv[1:] if a not in ("--run", "--keep-own")]
NEWDIR, PIDS = args[0], args[1:]
RX = re.compile(r'_([A-Za-z]+)_(M|F)(_[0-9a-f-]+)?\.jpg$')
NAME = {'AegeanBlue': ['Aegean Blue'], 'BeetrootPurple': ['Beetroot Purple'], 'DarkGreen': ['Royal Dark Green', 'Dark Green'],
        'White': ['White'], 'Black': ['Black'], 'Burgundy': ['Burgundy'], 'Pink': ['Pink']}
BK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'creatives/tee-redo/deleted_from_store')
Q = """query($id:ID!){ product(id:$id){ id handle title media(first:80){ nodes{ id ... on MediaImage{ image{ url } } } }
  variants(first:100){ nodes{ id availableForSale selectedOptions{name value} media(first:5){ nodes{ id } } } } } }"""
log = []
for pid in PIDS:
    g = pid if pid.startswith('gid') else 'gid://shopify/Product/' + pid
    p = gql(Q, {"id": g})["product"]; h = p["handle"]
    on = {}; links = {}
    for v in p["variants"]["nodes"]:
        c = {o["name"]: o["value"] for o in v["selectedOptions"]}.get("Color")
        on[c] = on.get(c, False) or v["availableForSale"]
        for m in v["media"]["nodes"]: links.setdefault(m["id"], set()).add(c)
    replace, delete = [], []
    for m in p["media"]["nodes"]:
        if not m.get("image"): continue
        url = m["image"]["url"]; n = url.split('/')[-1].split('?')[0]; r = RX.search(n)
        if r:
            code, g2 = r.group(1), r.group(2); sale = any(on.get(c) for c in NAME.get(code, [code]))
            new = os.path.join(NEWDIR, f'{h}__{code}.jpg')
            if g2 == 'M' and sale:
                if os.path.exists(new): replace.append((m["id"], new, n))
                else: print('  MISSING new mockup, left as is:', h, code)
            else: delete.append((m["id"], url, n, 'duplicate' if sale else 'colour off sale'))
        else:
            cs = links.get(m["id"])
            if cs and not KEEP_OWN and not any(on.get(c) for c in cs): delete.append((m["id"], url, n, 'your photo, colour off sale: ' + '/'.join(sorted(cs))))
    print(f'{p["title"]}: replace {len(replace)}, delete {len(delete)}')
    for a in replace: print('   replace', a[2], '<-', os.path.basename(a[1]))
    for a in delete: print('   delete ', a[2], '(' + a[3] + ')')
    log.append({"product": h, "replace": [a[2] for a in replace], "delete": [[a[2], a[3]] for a in delete]})
    if not RUN: continue
    os.makedirs(os.path.join(BK, h), exist_ok=True)
    for mid, url, n, why in delete:
        urllib.request.urlretrieve(url, os.path.join(BK, h, n))
    for mid, new, n in replace:
        RM.replace(g, mid, new)
    if delete:
        r = gql("""mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p, mediaIds:$m){ deletedMediaIds mediaUserErrors{message} } }""",
                {"p": g, "m": [a[0] for a in delete]})["productDeleteMedia"]
        if r["mediaUserErrors"]: print('  ERR delete', r["mediaUserErrors"])
print(('' if RUN else 'DRY RUN - ') + f'{len(PIDS)} products')
