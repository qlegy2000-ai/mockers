"""STOP WARS Regular Fit: owner's black-tee photo (media 46193177264297) becomes the Black image (owner OK 12 Dec);
delete my Black M/F mockups (backups deleted_from_store/). --run executes."""
import sys,os,urllib.request;sys.path.insert(0,'/home/user/mockers')
from shopify_upload_file import gql
P='gid://shopify/Product/10312811249833';M='gid://shopify/MediaImage/';NEW=M+'46193177264297';OLD=[M+'46482358730921',M+'46482359025833']
p=gql('query($id:ID!){product(id:$id){media(first:30){nodes{id ... on MediaImage{image{url}}}} variants(first:60){nodes{id title media(first:2){nodes{id}}}}}}',{'id':P})['product']
os.makedirs('deleted_from_store',exist_ok=True)
for m in p['media']['nodes']:
    if m['id'] in OLD: urllib.request.urlretrieve(m['image']['url'],'deleted_from_store/'+m['id'].split('/')[-1]+'_'+m['image']['url'].split('?')[0].split('/')[-1])
vs=[v['id'] for v in p['variants']['nodes'] if v['title'].startswith('Black /')]
print(len(vs),'black variants; backups ok')
if '--run' not in sys.argv: sys.exit()
d=gql('mutation($p:ID!,$vm:[ProductVariantDetachMediaInput!]!){productVariantDetachMedia(productId:$p,variantMedia:$vm){userErrors{message}}}',{'p':P,'vm':[{'variantId':v,'mediaIds':[OLD[0]]} for v in vs]});print(d)
a=gql('mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){productVariantAppendMedia(productId:$p,variantMedia:$vm){userErrors{message}}}',{'p':P,'vm':[{'variantId':v,'mediaIds':[NEW]} for v in vs]});print(a)
r=gql('mutation($p:ID!,$m:[ID!]!){productDeleteMedia(productId:$p,mediaIds:$m){deletedMediaIds mediaUserErrors{message}}}',{'p':P,'m':OLD});print(r)
