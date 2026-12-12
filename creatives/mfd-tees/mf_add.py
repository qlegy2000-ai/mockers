"""MF tees (12 Dec, owner OK): add one new image per on-sale colour after the cover, link each colour's variants to it.
Owner's older images stay in the gallery (unlinked).  SHOP=... TOKEN=proxy-injected python3 mf_add.py [--run]"""
import os, sys
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
import replace_media_lib as RM
RUN = '--run' in sys.argv
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'new')
P = {'10312799781033': 'middle-fingers-oversized-heavy-premium-tshirt', '10312799912105': 'middle-fingers-oversized-light-soft-tshirt',
     '10312800108713': 'middle-fingers-regular-fit-t-shirt'}
CODE = {'Aegean Blue': 'AegeanBlue', 'Beetroot Purple': 'BeetrootPurple', 'Black': 'Black', 'Burgundy': 'Burgundy', 'White': 'White'}
Q = """query($id:ID!){ product(id:$id){ title variants(first:100){ nodes{ id availableForSale selectedOptions{name value} media(first:5){ nodes{ id } } } } } }"""
for pid, h in P.items():
    g = 'gid://shopify/Product/' + pid; p = gql(Q, {'id': g})['product']
    by = {}
    for v in p['variants']['nodes']:
        c = {o['name']: o['value'] for o in v['selectedOptions']}['Color']
        if v['availableForSale']: by.setdefault(c, []).append(v)
    for pos, c in enumerate(sorted(by, key=lambda c: ['Black', 'White', 'Burgundy', 'Beetroot Purple', 'Aegean Blue'].index(c)), start=1):
        f = os.path.join(D, f'{h}__{CODE[c]}.jpg'); vs = by[c]
        print(p['title'], c, len(vs), 'variants <-', os.path.basename(f), 'pos', pos, 'OK' if os.path.exists(f) else 'MISSING')
        if not RUN: continue
        new = RM.upload(f, g, f"{p['title']} - {c}")
        det = [{'variantId': v['id'], 'mediaIds': [m['id'] for m in v['media']['nodes']]} for v in vs if v['media']['nodes']]
        if det: gql("""mutation($p:ID!,$vm:[ProductVariantDetachMediaInput!]!){ productVariantDetachMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""", {'p': g, 'vm': det})
        a = gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){ productVariantAppendMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""",
                {'p': g, 'vm': [{'variantId': v['id'], 'mediaIds': [new]} for v in vs]})['productVariantAppendMedia']
        if a['userErrors']: print('  ERR', a['userErrors'])
        gql("""mutation($id:ID!,$m:[MoveInput!]!){ productReorderMedia(id:$id, moves:$m){ mediaUserErrors{ message } } }""", {'id': g, 'm': [{'id': new, 'newPosition': str(pos)}]})
