# Find on-sale colours (hoodie/sweatshirt/tees) whose variants link NO photo. Read-only.
import sys,json,time; sys.path.insert(0,'/home/user/mockers')
from shopify_upload_file import gql as _g
def gql(q,v=None):
    for i in range(8):
        try: return _g(q,v)
        except BaseException as e:
            if 'hrottl' not in str(e): raise
            time.sleep(4*(i+1))
Q="""query($c:String){ products(first:10, after:$c, query:"status:active"){ pageInfo{hasNextPage endCursor}
 nodes{ id handle productType media(first:40){ nodes{ id ... on MediaImage{ image{ url } } } }
 variants(first:60){ nodes{ id selectedOptions{name value} availableForSale media(first:1){ nodes{ id } } } } } } }"""
T={'Hoodie','Sweatshirt','Oversized Heavy Premium','Oversized Light-Soft','Regular Fit T-Shirt'}
c=None; out=[]; types=set()
while True:
    r=gql(Q,{"c":c})["products"]
    for p in r["nodes"]:
        types.add(p["productType"])
        cols={}
        for v in p["variants"]["nodes"]:
            col={o["name"]:o["value"] for o in v["selectedOptions"]}.get("Color")
            if not col or not v["availableForSale"]: continue
            cols.setdefault(col,[]).append((v["id"],[m["id"] for m in v["media"]["nodes"]]))
        for col,vs in cols.items():
            if not all(m for _,m in vs):
                out.append(dict(handle=p["handle"],id=p["id"],type=p["productType"],colour=col,variants=[i for i,_ in vs],vm=vs,gallery=[(m["id"],m["image"]["url"].split('/')[-1].split('?')[0]) for m in p["media"]["nodes"] if m.get("image")]))
    if not r["pageInfo"]["hasNextPage"]: break
    c=r["pageInfo"]["endCursor"]
json.dump(out,open('unlinked_scan.json','w'),indent=1)
print(len(out),'colours with no linked photo'); print(sorted(types))
from collections import Counter; print(Counter(o['type'] for o in out))
for o in out[:60]: print(o['handle'],'|',o['colour'],'|',len(o['gallery']))
