"""THERAPY: keep ONE image per colour (owner 12 Dec rule, mix men/women), link variants, set weights, publish 4 channels.
  SHOP=... TOKEN=proxy-injected python3 trim_publish.py [--run]"""
import sys; sys.path.insert(0,'/home/user/mockers')
from shopify_upload_file import gql
RUN='--run' in sys.argv
KEEP={'10391207936169':({'Offwhite':'Sweatshirt__Offwhite__C','Black':'Sweatshirt__Black__C','Dark Blue':'Sweatshirt__DarkBlue__A',
                          'Dark Green':'Sweatshirt__DarkGreen__C','Beetroot Purple':'Sweatshirt__BeetrootPurple__owner'},0.8),
      '10391208460457':({'Offwhite':'Hoodie__Offwhite__C','Black':'Hoodie__Black__A','Aegean Blue':'Hoodie__AegeanBlue__C',
                          'Iron Grey':'Hoodie__IronGrey__C','Purple':'Hoodie__Purple__A'},0.9)}
pubs=gql('{ publications(first:25){ nodes{ id name } } }')['publications']['nodes']
want=[p for p in pubs if any(k in p['name'].lower() for k in ('online store','point of sale','facebook','tiktok'))]
for pid,(keep,wt) in KEEP.items():
    g='gid://shopify/Product/'+pid
    p=gql('''query($id:ID!){ product(id:$id){ title media(first:50){ nodes{ id ... on MediaImage{ image{ url } } } }
             variants(first:100){ nodes{ id selectedOptions{ name value } inventoryItem{ id } } } } }''',{'id':g})['product']
    media=[(m['id'],m['image']['url'].split('?')[0].rsplit('/',1)[1]) for m in p['media']['nodes']]
    keepid={}; delete=[]
    for i,(mid,fn) in enumerate(media):
        hit=[c for c,stem in keep.items() if fn.startswith(stem)]
        if i==0: continue                      # cover
        if hit and hit[0] not in keepid: keepid[hit[0]]=mid
        else: delete.append((mid,fn))
    print(p['title'],'| keep',{c:[fn for m,fn in media if m==v][0] for c,v in keepid.items()},'| delete',[fn for _,fn in delete])
    assert len(keepid)==5, keepid
    if not RUN: continue
    vm=[{'variantId':v['id'],'mediaIds':[keepid[{o['name']:o['value'] for o in v['selectedOptions']}['Color']]]} for v in p['variants']['nodes']]
    # detach old variant media first, then attach the kept one
    cur=gql('''query($id:ID!){ product(id:$id){ variants(first:100){ nodes{ id media(first:5){ nodes{ id } } } } } }''',{'id':g})['product']['variants']['nodes']
    det=[{'variantId':v['id'],'mediaIds':[m['id'] for m in v['media']['nodes']]} for v in cur if v['media']['nodes']]
    if det: print(' detach',gql('mutation($p:ID!,$vm:[ProductVariantDetachMediaInput!]!){ productVariantDetachMedia(productId:$p,variantMedia:$vm){ userErrors{ message } } }',{'p':g,'vm':det})['productVariantDetachMedia']['userErrors'])
    print(' attach',gql('mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){ productVariantAppendMedia(productId:$p,variantMedia:$vm){ userErrors{ message } } }',{'p':g,'vm':vm})['productVariantAppendMedia']['userErrors'])
    print(' delete',gql('mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p,mediaIds:$m){ deletedMediaIds mediaUserErrors{ message } } }',{'p':g,'m':[m for m,_ in delete]})['productDeleteMedia']['mediaUserErrors'])
    vu=[{'id':v['id'],'inventoryItem':{'measurement':{'weight':{'value':wt,'unit':'KILOGRAMS'}}}} for v in p['variants']['nodes']]
    print(' weights',gql('mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p,variants:$v){ userErrors{ message } } }',{'p':g,'v':vu})['productVariantsBulkUpdate']['userErrors'])
    print(' status',gql('mutation($p:ProductUpdateInput!){ productUpdate(product:$p){ product{ status } userErrors{ message } } }',{'p':{'id':g,'status':'ACTIVE'}})['productUpdate'])
    print(' publish',[p_['name'] for p_ in want],gql('mutation($id:ID!,$in:[PublicationInput!]!){ publishablePublish(id:$id,input:$in){ userErrors{ message } } }',{'id':g,'in':[{'publicationId':x['id']} for x in want]})['publishablePublish']['userErrors'])
