#!/usr/bin/env python3
"""NUDISM sweatshirt image redo (owner OK 10 Dec: 'yes white ink on darks, replace them').
Keeps the cover (first image), uploads one new mockup per colour (new/nudism-sweatshirt__<colour>.jpg),
links it to that colour's variants, deletes every other old image (copies saved to deleted_from_store/).
  SHOP=... TOKEN=proxy-injected python3 creatives/nudism-redo/nudism_redo.py [--run] [--only black,offwhite]"""
import os, sys, urllib.request
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); sys.path.insert(0, ROOT)
from shopify_upload_file import gql
import replace_media_lib as RM
RUN = '--run' in sys.argv
PID = 'gid://shopify/Product/10312805941417'
HERE = os.path.dirname(os.path.abspath(__file__))
COL = {'Black': 'black', 'Offwhite': 'offwhite', 'Dark Blue': 'darkblue', 'Dark Green': 'darkgreen', 'Beetroot Purple': 'beetroot'}
Q = """query($id:ID!){ product(id:$id){ title media(first:40){ nodes{ id ... on MediaImage{ image{ url } } } }
 variants(first:60){ nodes{ id selectedOptions{name value} media(first:5){ nodes{ id } } } } } }"""
p = gql(Q, {'id': PID})['product']
media = p['media']['nodes']; cover = media[0]
new_files = {c: os.path.join(HERE, 'new', f'nudism-sweatshirt__{k}.jpg') for c, k in COL.items()}
new_files = {c: f for c, f in new_files.items() if os.path.exists(f)}
already = [m for m in media[1:] if 'nudism-sweatshirt__' in m['image']['url']]
old = [m for m in media[1:] if m not in already]
print('keep cover', cover['image']['url'].split('/')[-1].split('?')[0])
done_cols = {c for c, k in COL.items() for m in already if f'__{k}' in m['image']['url']}
todo = {c: f for c, f in new_files.items() if c not in done_cols}
for c, f in todo.items(): print('add', c, os.path.basename(f))
for m in old: print('delete', m['image']['url'].split('/')[-1].split('?')[0])
if not RUN: print('DRY RUN'); sys.exit()
bk = os.path.join(HERE, 'deleted_from_store'); os.makedirs(bk, exist_ok=True)
for m in old:
    urllib.request.urlretrieve(m['image']['url'], os.path.join(bk, m['image']['url'].split('/')[-1].split('?')[0]))
vm_old = [{'variantId': v['id'], 'mediaIds': [x['id'] for x in v['media']['nodes']]} for v in p['variants']['nodes'] if v['media']['nodes']]
if vm_old and old:
    gql("""mutation($p:ID!,$vm:[ProductVariantDetachMediaInput!]!){ productVariantDetachMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""", {'p': PID, 'vm': vm_old})
for c, f in todo.items():
    mid = RM.upload(f, PID, f"{p['title']} - {c}")
    vids = [v['id'] for v in p['variants']['nodes'] if {o['name']: o['value'] for o in v['selectedOptions']}.get('Color') == c]
    r = gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){ productVariantAppendMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""",
            {'p': PID, 'vm': [{'variantId': v, 'mediaIds': [mid]} for v in vids]})['productVariantAppendMedia']
    print('added', c, mid, r['userErrors'] or 'ok')
if old:
    r = gql("""mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p, mediaIds:$m){ deletedMediaIds mediaUserErrors{message} } }""",
            {'p': PID, 'm': [m['id'] for m in old]})['productDeleteMedia']
    print('deleted', len(r['deletedMediaIds'] or []), r['mediaUserErrors'] or '')
