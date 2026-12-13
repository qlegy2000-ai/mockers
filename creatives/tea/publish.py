"""Rename tea design to PEOPLE IN A BAG + publish (owner OK 13 Dec). [--run]"""
import sys; sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
RUN = '--run' in sys.argv
P = {'10392836866217': ('Hoodie', ['design:people-in-a-bag','hoodie','people in a bag','Oversized Hoodie','season:winter','style:hoodie']),
     '10392836800681': ('Sweatshirt', ['design:people-in-a-bag','sweatshirt','people in a bag','Oversized Sweatshirt','season:winter','style:sweatshirt'])}
pubs = gql('{ publications(first:25){ nodes{ id name } } }')['publications']['nodes']
want = [p for p in pubs if any(k in p['name'].lower() for k in ('online store', 'point of sale', 'facebook', 'tiktok'))]
print('channels:', [p['name'] for p in want])
for i, (line, tags) in P.items():
    g = 'gid://shopify/Product/' + i
    inp = {'id': g, 'title': f'PEOPLE IN A BAG Oversized {line}', 'handle': f'people-in-a-bag-{line.lower()}',
           'tags': tags, 'status': 'ACTIVE', 'redirectNewHandle': True,
           'metafields': [{'namespace': 'custom', 'key': 'design_id', 'type': 'single_line_text_field', 'value': 'people-in-a-bag'},
                          {'namespace': 'custom', 'key': 'design_title', 'type': 'single_line_text_field', 'value': 'PEOPLE IN A BAG'}]}
    print(inp['title'], inp['handle'])
    if not RUN: continue
    r = gql('mutation($p:ProductUpdateInput!){ productUpdate(product:$p){ product{ status handle } userErrors{ field message } } }', {'p': inp})['productUpdate']
    r2 = gql('mutation($id:ID!,$in:[PublicationInput!]!){ publishablePublish(id:$id,input:$in){ userErrors{ message } } }',
             {'id': g, 'in': [{'publicationId': p['id']} for p in want]})['publishablePublish']
    print('  ', r['product'], r['userErrors'], r2['userErrors'])
