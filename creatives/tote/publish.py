"""Publish the 67 tote drafts (owner OK 13 Dec): status ACTIVE + Online Store, POS, FB & IG, TikTok.
  SHOP=... TOKEN=proxy-injected python3 publish.py [--run]"""
import sys, json, os; sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
RUN = '--run' in sys.argv
ids = [c['id'] for c in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'created.json')))]
pubs = gql('{ publications(first:25){ nodes{ id name } } }')['publications']['nodes']
want = [p for p in pubs if any(k in p['name'].lower() for k in ('online store', 'point of sale', 'facebook', 'tiktok'))]
print(len(ids), 'products; channels:', [p['name'] for p in want])
bad = 0
for g in ids:
    if not RUN: continue
    r = gql('mutation($p:ProductUpdateInput!){ productUpdate(product:$p){ product{ status } userErrors{ message } } }', {'p': {'id': g, 'status': 'ACTIVE'}})['productUpdate']
    r2 = gql('mutation($id:ID!,$in:[PublicationInput!]!){ publishablePublish(id:$id,input:$in){ userErrors{ message } } }',
             {'id': g, 'in': [{'publicationId': p['id']} for p in want]})['publishablePublish']
    if r['userErrors'] or r2['userErrors']: bad += 1; print('!!', g, r['userErrors'], r2['userErrors'])
print('errors', bad)
