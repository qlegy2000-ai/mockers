"""PEOPLE IN A BAG tees (owner OK 14 Dec): weights 0.5, siblings incl. hoodie+sweatshirt, ACTIVE + 4 channels. [--run]"""
import sys, json; sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
RUN = '--run' in sys.argv
TEES = ['10392933433513', '10392933957801', '10392935170217']
ALL = TEES + ['10392836800681', '10392836866217']  # regular, light, heavy, sweatshirt, hoodie
G = lambda i: 'gid://shopify/Product/' + i
pubs = gql('{ publications(first:25){ nodes{ id name } } }')['publications']['nodes']
want = [p for p in pubs if any(k in p['name'].lower() for k in ('online store', 'point of sale', 'facebook', 'tiktok'))]
print('channels', [p['name'] for p in want])
if not RUN: sys.exit('dry run')
for i in TEES:
    v = gql('query($i:ID!){product(id:$i){variants(first:50){nodes{id}}}}', {'i': G(i)})['product']['variants']['nodes']
    r = gql('mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkUpdate(productId:$p,variants:$v){userErrors{message}}}',
            {'p': G(i), 'v': [{'id': x['id'], 'inventoryItem': {'measurement': {'weight': {'value': 0.5, 'unit': 'KILOGRAMS'}}}} for x in v]})
    r1 = gql('mutation($p:ProductUpdateInput!){ productUpdate(product:$p){ product{ status handle } userErrors{ message } } }', {'p': {'id': G(i), 'status': 'ACTIVE'}})['productUpdate']
    r2 = gql('mutation($id:ID!,$in:[PublicationInput!]!){ publishablePublish(id:$id,input:$in){ userErrors{ message } } }',
             {'id': G(i), 'in': [{'publicationId': p['id']} for p in want]})['publishablePublish']
    print(i, r['productVariantsBulkUpdate']['userErrors'], r1['product'], r1['userErrors'], r2['userErrors'])
order = json.dumps([G(i) for i in ALL])
r = gql('mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){ userErrors{ message } } }',
        {'m': [{'ownerId': G(i), 'namespace': 'custom', 'key': 'sibling_styles', 'type': 'list.product_reference', 'value': order} for i in ALL]})
print('siblings', r['metafieldsSet']['userErrors'])
