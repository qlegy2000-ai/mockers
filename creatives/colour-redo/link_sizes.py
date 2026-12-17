# Link each colour's existing photo to the sizes of that colour that have no photo linked (unlinked_scan.json). [--run]
import sys,json,time; sys.path.insert(0,'/home/user/mockers')
from shopify_upload_file import gql as _g
def gql(q,v=None):
    for i in range(8):
        try: return _g(q,v)
        except BaseException as e:
            if 'hrottl' not in str(e): raise
            time.sleep(4*(i+1))
O=json.load(open('unlinked_scan.json')); RUN='--run' in sys.argv; n=0; log=[]
for x in O:
    vm=[{"variantId":v,"mediaIds":[x['photo']]} for v,ms in x['vm'] if not ms]; n+=len(vm)
    if not RUN: continue
    r=gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){ productVariantAppendMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""",{"p":x['id'],"vm":vm})["productVariantAppendMedia"]
    if r["userErrors"]: print("ERR",x['handle'],x['colour'],r["userErrors"])
    log.append(dict(handle=x['handle'],colour=x['colour'],photo=x['photo'],variants=[v["variantId"] for v in vm]))
json.dump(log,open('link_sizes_log.json','w'),indent=1) if RUN else None
print('DRY RUN' if not RUN else 'done',len(O),'colours',n,'sizes')
