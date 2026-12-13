"""Create the black TOTE BAG products as DRAFT (owner 13 Dec: price 499, keep parodies).
One product per design: title '<DESIGN> - Tote Bag', handle '<design>-tote-bag', type 'Tote Bag',
accessory template 'acc', one variant (499 EGP, untracked + CONTINUE, 0.5 kg), image = creatives/tote/new/<design>.jpg,
added to the accessories collection. NOT published to any channel (draft review first).
  SHOP=mockers-shop.myshopify.com TOKEN=proxy-injected python3 create_totes.py [--run] [design ...]"""
import json, os, sys, time, urllib.request
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
RUN = '--run' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
TITLES = json.load(open(f'{HERE}/titles.json'))
only = [a for a in sys.argv[1:] if not a.startswith('--')]
PRICE = '499.00'

BODY = """<p><strong>{t}</strong> on a black canvas tote. Your opinion, now with handles.</p>
<p>Built for groceries, laptops, gym kits and everything you swear you'll organise later. The print sits clean and centred on the front, big enough to read, small enough to look sharp.</p>
<ul>
<li><strong>Bag:</strong> sturdy deep-black canvas with long shoulder handles</li>
<li><strong>Print:</strong> Mockers original design, centred on the front</li>
<li><strong>Made to order:</strong> printed just for you</li>
<li><strong>Egypt:</strong> free delivery, cash on delivery available</li>
</ul>
<p><strong>Care:</strong> wash inside out in cold water, hang to dry, do not iron over the print.</p>"""

def stage(path):
    name = os.path.basename(path)
    t = gql('mutation($i:[StagedUploadInput!]!){stagedUploadsCreate(input:$i){stagedTargets{url resourceUrl parameters{name value}} userErrors{message}}}',
            {'i': [{'filename': name, 'mimeType': 'image/jpeg', 'resource': 'IMAGE', 'httpMethod': 'POST', 'fileSize': str(os.path.getsize(path))}]})['stagedUploadsCreate']
    tgt = t['stagedTargets'][0]; b = '----mk' + os.urandom(8).hex(); body = b''
    for p in tgt['parameters']:
        body += f'--{b}\r\nContent-Disposition: form-data; name="{p["name"]}"\r\n\r\n{p["value"]}\r\n'.encode()
    body += f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\nContent-Type: image/jpeg\r\n\r\n'.encode()
    body += open(path, 'rb').read() + f'\r\n--{b}--\r\n'.encode()
    urllib.request.urlopen(urllib.request.Request(tgt['url'], data=body, headers={'Content-Type': f'multipart/form-data; boundary={b}'}), timeout=180).read()
    return tgt['resourceUrl']

acc = gql('{ collections(first:1, query:"handle:accessories"){nodes{id title}} }')['collections']['nodes']
print('accessories collection:', acc)
existing = {n['handle'] for n in gql('{ products(first:100, query:"product_type:\'Tote Bag\'"){nodes{handle}} }')['products']['nodes']}
done = []
for d, title in TITLES.items():
    if only and d not in only: continue
    handle = f'{d}-tote-bag'; img = f'{HERE}/new/{d}.jpg'
    if handle in existing: print('skip (exists)', handle); continue
    if not os.path.exists(img): print('!! missing image', img); continue
    print(('RUN ' if RUN else 'DRY ') + f'{title} - Tote Bag  [{handle}]')
    if not RUN: continue
    src = stage(img)
    r = gql('''mutation($p:ProductCreateInput!,$m:[CreateMediaInput!]){productCreate(product:$p, media:$m){
               product{ id variants(first:1){nodes{id inventoryItem{id}}} } userErrors{field message}}}''',
            {'p': {'title': f'{title} - Tote Bag', 'handle': handle, 'productType': 'Tote Bag', 'vendor': 'mockers-shop',
                   'templateSuffix': 'acc', 'status': 'DRAFT', 'descriptionHtml': BODY.format(t=title),
                   'tags': ['Tote Bag', 'Accessories', title]},
             'm': [{'originalSource': src, 'mediaContentType': 'IMAGE', 'alt': f'{title} black canvas tote bag'}]})['productCreate']
    if r['userErrors']: print('   !!', r['userErrors']); continue
    pid = r['product']['id']; v = r['product']['variants']['nodes'][0]
    u = gql('''mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkUpdate(productId:$id, variants:$v){userErrors{field message}}}''',
            {'id': pid, 'v': [{'id': v['id'], 'price': PRICE, 'inventoryPolicy': 'CONTINUE',
                               'inventoryItem': {'tracked': False, 'measurement': {'weight': {'value': 0.5, 'unit': 'KILOGRAMS'}}}}]})['productVariantsBulkUpdate']
    if u['userErrors']: print('   !! variant', u['userErrors'])
    if acc:
        a = gql('mutation($id:ID!,$p:[ID!]!){collectionAddProducts(id:$id, productIds:$p){userErrors{message}}}', {'id': acc[0]['id'], 'p': [pid]})['collectionAddProducts']
        if a['userErrors']: print('   !! collection', a['userErrors'])
    done.append({'design': d, 'id': pid, 'handle': handle}); print('   ok', pid)
    time.sleep(0.5)
if done:
    prev = json.load(open(f'{HERE}/created.json')) if os.path.exists(f'{HERE}/created.json') else []
    json.dump(prev + done, open(f'{HERE}/created.json', 'w'), indent=1)
print('created', len(done))
