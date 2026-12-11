#!/usr/bin/env python3
"""NUDISM male set live (owner OK 11 Dec 'yes put them live'). For hoodie + sweatshirt: keep cover,
back up + delete every other image, upload 2 images per colour (model A then B, colour order = variant order),
link model A image to that colour's variants.
  SHOP=... TOKEN=proxy-injected python3 creatives/nudism-redo/male_live.py [--run]"""
import os, sys, urllib.request
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); sys.path.insert(0, ROOT)
from shopify_upload_file import gql
import replace_media_lib as RM
RUN = '--run' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__)); MD = os.path.join(HERE, 'male')
PRODS = {'nudism-hoodie': '10312805613737', 'nudism-sweatshirt': '10312805941417'}
Q = """query($id:ID!){ product(id:$id){ title media(first:50){ nodes{ id ... on MediaImage{ image{ url } } } }
 variants(first:60){ nodes{ id selectedOptions{name value} media(first:5){ nodes{ id } } } } } }"""
fn = lambda u: u.split('/')[-1].split('?')[0]
for h, pid in PRODS.items():
    PID = 'gid://shopify/Product/' + pid
    p = gql(Q, {'id': PID})['product']; media = p['media']['nodes']; cover = media[0]; old = media[1:]
    cols = []
    for v in p['variants']['nodes']:
        c = {o['name']: o['value'] for o in v['selectedOptions']}['Color']
        if c not in cols: cols.append(c)
    files = {c: [os.path.join(MD, f"{h}__{c.replace(' ', '')}__{m}.jpg") for m in 'AB'] for c in cols}
    print(p['title'], '| keep cover', fn(cover['image']['url']))
    for c, fs in files.items():
        for f in fs: assert os.path.exists(f), f
        print('  add', c, [os.path.basename(f) for f in fs])
    for m in old: print('  delete', fn(m['image']['url']))
    if not RUN: continue
    bk = os.path.join(HERE, 'deleted_from_store', h); os.makedirs(bk, exist_ok=True)
    for m in old: urllib.request.urlretrieve(m['image']['url'], os.path.join(bk, fn(m['image']['url'])))
    vm = [{'variantId': v['id'], 'mediaIds': [x['id'] for x in v['media']['nodes']]} for v in p['variants']['nodes'] if v['media']['nodes']]
    if vm:
        r = gql("""mutation($p:ID!,$vm:[ProductVariantDetachMediaInput!]!){ productVariantDetachMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""", {'p': PID, 'vm': vm})
        print('  detached', len(vm), r['productVariantDetachMedia']['userErrors'] or 'ok')
    if old:
        r = gql("""mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p, mediaIds:$m){ deletedMediaIds mediaUserErrors{message} } }""",
                {'p': PID, 'm': [m['id'] for m in old]})['productDeleteMedia']
        print('  deleted', len(r['deletedMediaIds'] or []), r['mediaUserErrors'] or '')
    for c, (fa, fb) in files.items():
        ma = RM.upload(fa, PID, f"{p['title']} - {c}"); mb = RM.upload(fb, PID, f"{p['title']} - {c}")
        vids = [v['id'] for v in p['variants']['nodes'] if {o['name']: o['value'] for o in v['selectedOptions']}['Color'] == c]
        r = gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){ productVariantAppendMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""",
                {'p': PID, 'vm': [{'variantId': v, 'mediaIds': [ma]} for v in vids]})['productVariantAppendMedia']
        print('  added', c, ma, mb, r['userErrors'] or 'ok')
