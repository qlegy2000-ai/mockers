"""MILLENNIALS hoodie+sweatshirt: replace our small mockups with new/ images (owner OK 10 Dec). Owner photos + cover kept.
  SHOP=... TOKEN=proxy-injected python3 creatives/millennials-2x/winter_live.py [--run]"""
import os, re, sys, urllib.request
R = '/home/user/mockers'; sys.path.insert(0, R)
from shopify_upload_file import gql
import replace_media_lib as RM
RUN = '--run' in sys.argv
NEW = R + '/creatives/millennials-2x/new'; BK = R + '/creatives/millennials-2x/deleted_from_store'
NAME = {'AegeanBlue': 'Aegean Blue', 'IronGrey': 'Iron Grey', 'BeetrootPurple': 'Beetroot Purple', 'DarkBlue': 'Dark Blue', 'DarkGreen': 'Dark Green'}
RX = re.compile(r'^[Mm]illennials_(?:Hoodie|Sweatshirt)_([A-Za-z]+)')
Q = """query($id:ID!){ product(id:$id){ title handle media(first:80){ nodes{ id ... on MediaImage{ image{ url } } } }
  variants(first:100){ nodes{ id selectedOptions{name value} } } } }"""
for pid in ['10312800174249', '10312800501929']:
    g = 'gid://shopify/Product/' + pid; p = gql(Q, {'id': g})['product']; h = p['handle']
    old = {}
    for m in p['media']['nodes']:
        n = m['image']['url'].split('/')[-1].split('?')[0]; r = RX.match(n)
        if r: old.setdefault(r.group(1), []).append((m['id'], m['image']['url'], n))
    new = {f[len(h) + 2:-4]: os.path.join(NEW, f) for f in os.listdir(NEW) if f.startswith(h + '__')}
    print(p['title'])
    for code, f in sorted(new.items()):
        o = old.pop(code, [])
        print('  ', code, 'replace ' + o[0][2] if o else 'ADD (no old image)', ('+ delete ' + ', '.join(x[2] for x in o[1:])) if len(o) > 1 else '')
        if not RUN: continue
        os.makedirs(os.path.join(BK, h), exist_ok=True)
        for _, u, n in o: urllib.request.urlretrieve(u, os.path.join(BK, h, n))
        if o:
            RM.replace(g, o[0][0], f)
            if len(o) > 1: gql('mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p, mediaIds:$m){ deletedMediaIds } }', {'p': g, 'm': [x[0] for x in o[1:]]})
        else:
            mid = RM.upload(f, g, p['title'])
        # make sure every variant of this colour shows the new image
        cur = gql(Q, {'id': g})['product']
        mid = mid if not o else None
        if mid is None:
            mid = [m['id'] for m in cur['media']['nodes'] if m.get('image') and os.path.basename(f)[:-4] in m['image']['url']][-1]
        vids = [v['id'] for v in cur['variants']['nodes'] if {x['name']: x['value'] for x in v['selectedOptions']}.get('Color') == NAME.get(code, code)]
        gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){ productVariantAppendMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""",
            {'p': g, 'vm': [{'variantId': v, 'mediaIds': [mid]} for v in vids]})
    for code, o in old.items():
        print('   delete (colour has no new image / off sale):', [x[2] for x in o])
        if RUN:
            os.makedirs(os.path.join(BK, h), exist_ok=True)
            for _, u, n in o: urllib.request.urlretrieve(u, os.path.join(BK, h, n))
            gql('mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p, mediaIds:$m){ deletedMediaIds } }', {'p': g, 'm': [x[0] for x in o]})
print('RUN' if RUN else 'DRY RUN')
