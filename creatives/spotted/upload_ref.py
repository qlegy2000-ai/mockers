"""Upload reference images to Shopify Files (GenericFile, cdn.shopify.com) so Canva can import them by URL."""
import sys, time, os
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql, multipart
import urllib.request
for path in sys.argv[1:]:
    name = os.path.basename(path); data = open(path, 'rb').read()
    t = gql('mutation($i:[StagedUploadInput!]!){stagedUploadsCreate(input:$i){stagedTargets{url resourceUrl parameters{name value}} userErrors{message}}}',
            {'i': [{'resource': 'FILE', 'filename': name, 'mimeType': 'image/jpeg', 'httpMethod': 'POST', 'fileSize': str(len(data))}]})['stagedUploadsCreate']['stagedTargets'][0]
    body, ct = multipart([(p['name'], p['value']) for p in t['parameters']], name, data, 'image/jpeg')
    urllib.request.urlopen(urllib.request.Request(t['url'], body, {'Content-Type': ct}), timeout=300).read()
    f = gql('mutation($f:[FileCreateInput!]!){fileCreate(files:$f){files{id} userErrors{message}}}',
            {'f': [{'originalSource': t['resourceUrl'], 'contentType': 'FILE', 'alt': name}]})['fileCreate']
    fid = f['files'][0]['id']
    for _ in range(60):
        n = gql('query($id:ID!){node(id:$id){... on GenericFile{url}}}', {'id': fid})['node']
        if n and n.get('url'): print(path, n['url'], flush=True); break
        time.sleep(3)
