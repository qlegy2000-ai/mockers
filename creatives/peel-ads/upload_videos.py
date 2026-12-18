"""Upload peel videos to Shopify Files as GenericFile (cdn.shopify.com URL) for Meta's URL upload.
  SHOP=mockers-shop.myshopify.com TOKEN=proxy-injected python3 upload_videos.py out3/a.mp4 ..."""
import sys, time, os, json
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql, multipart
import urllib.request
res = {}
for path in sys.argv[1:]:
    name = 'mk-peel-' + os.path.basename(path); data = open(path, 'rb').read()
    t = gql('mutation($i:[StagedUploadInput!]!){stagedUploadsCreate(input:$i){stagedTargets{url resourceUrl parameters{name value}} userErrors{message}}}',
            {'i': [{'resource': 'FILE', 'filename': name, 'mimeType': 'video/mp4', 'httpMethod': 'POST', 'fileSize': str(len(data))}]})['stagedUploadsCreate']['stagedTargets'][0]
    body, ct = multipart([(p['name'], p['value']) for p in t['parameters']], name, data, 'video/mp4')
    urllib.request.urlopen(urllib.request.Request(t['url'], body, {'Content-Type': ct}), timeout=300).read()
    f = gql('mutation($f:[FileCreateInput!]!){fileCreate(files:$f){files{id} userErrors{message}}}',
            {'f': [{'originalSource': t['resourceUrl'], 'contentType': 'FILE', 'alt': name}]})['fileCreate']
    if f['userErrors']: raise SystemExit(f['userErrors'])
    fid = f['files'][0]['id']
    for _ in range(60):
        n = gql('query($id:ID!){node(id:$id){... on GenericFile{fileStatus url}}}', {'id': fid})['node']
        if n and n.get('url'): res[path] = n['url']; print(path, n['url'], flush=True); break
        time.sleep(3)
json.dump(res, open('uploaded_urls.json', 'w'), indent=1)
