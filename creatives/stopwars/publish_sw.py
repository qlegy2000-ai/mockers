"""STOP WARS sweatshirt: replace the 5 colour images (owner OK 12 Dec), link each to every size of its colour,
delete Burgundy + Cashmere Pink images (unsold colours). Backups in deleted_from_store/. --run executes."""
import sys,os,urllib.request;sys.path.insert(0,'/home/user/mockers')
from shopify_upload_file import gql
from replace_media_lib import replace
RUN='--run' in sys.argv; P='gid://shopify/Product/10312811348137'; M='gid://shopify/MediaImage/'
JOBS={'Black':'46192957653161','Offwhite':'46192957685929','Dark Green':'46192957784233','Beetroot Purple':'46192957817001','Dark Blue':'46192957849769'}
FILE={'Black':'Black','Offwhite':'Offwhite','Dark Green':'DarkGreen','Beetroot Purple':'BeetrootPurple','Dark Blue':'DarkBlue'}
DEL=['46192957718697','46192957751465']
p=gql('query($id:ID!){product(id:$id){media(first:50){nodes{id ... on MediaImage{image{url}}}} variants(first:100){nodes{id title media(first:2){nodes{id}}}}}}',{'id':P})['product']
os.makedirs('deleted_from_store',exist_ok=True)
for m in p['media']['nodes']:
    i=m['id'].split('/')[-1]
    if i in list(JOBS.values())+DEL:
        f='deleted_from_store/'+i+'_'+m['image']['url'].split('/')[-1].split('?')[0]
        if not os.path.exists(f): urllib.request.urlretrieve(m['image']['url'],f)
print('backups ok'); 
if not RUN: print('dry run:',JOBS,DEL); sys.exit()
for c,old in JOBS.items():
    new=replace(P,M+old,f'new/stop-wars-sweatshirt__{FILE[c]}.jpg')
    vs=[v['id'] for v in p['variants']['nodes'] if v['title'].startswith(c+' /') and not v['media']['nodes']]
    if vs:
        r=gql('mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){productVariantAppendMedia(productId:$p,variantMedia:$vm){userErrors{message}}}',{'p':P,'vm':[{'variantId':v,'mediaIds':[new]} for v in vs]})
        print(c,new,'linked extra',len(vs),r['productVariantAppendMedia']['userErrors'])
    else: print(c,new)
r=gql('mutation($p:ID!,$m:[ID!]!){productDeleteMedia(productId:$p,mediaIds:$m){deletedMediaIds mediaUserErrors{message}}}',{'p':P,'m':[M+d for d in DEL]})
print('deleted',r['productDeleteMedia'])
