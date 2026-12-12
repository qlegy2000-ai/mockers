"""Publish the BOOOOOBS tee drafts (owner OK 12 Dec): status ACTIVE + Online Store, POS, FB & IG, TikTok.
  SHOP=... TOKEN=proxy-injected python3 publish.py [--run]"""
import sys; sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
RUN = '--run' in sys.argv
IDS = ['10390812786857', '10390812917929', '10390812950697']
pubs = gql('{ publications(first:25){ nodes{ id name } } }')['publications']['nodes']
want = [p for p in pubs if any(k in p['name'].lower() for k in ('online store', 'point of sale', 'facebook', 'tiktok'))]
print('channels:', [p['name'] for p in want], '| all:', [p['name'] for p in pubs])
for i in IDS:
    g = 'gid://shopify/Product/' + i
    print('product', i)
    if not RUN: continue
    r = gql('mutation($p:ProductUpdateInput!){ productUpdate(product:$p){ product{ status } userErrors{ message } } }', {'p': {'id': g, 'status': 'ACTIVE'}})['productUpdate']
    r2 = gql('mutation($id:ID!,$in:[PublicationInput!]!){ publishablePublish(id:$id,input:$in){ userErrors{ message } } }',
             {'id': g, 'in': [{'publicationId': p['id']} for p in want]})['publishablePublish']
    print('  ', r['product'], r['userErrors'], r2['userErrors'])
