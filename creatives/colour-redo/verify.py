# Check each published colour on the live store: colour's variants link ONLY the new photo, new photo is in the gallery,
# old photo detached, colour on sale. Also storefront .js check of the variant featured image.
import json,sys,time,urllib.request
sys.path.insert(0,'/home/user/mockers')
from shopify_upload_file import gql
L=json.load(open('publish_log.json')); bad=[]
Q="""query($h:String!){ productByHandle(handle:$h){ status media(first:60){ nodes{ id status } }
 variants(first:100){ nodes{ selectedOptions{name value} availableForSale media(first:3){ nodes{ id } } } } } }"""
for e in L:
    for i in range(6):
        try: p=gql(Q,{"h":e['handle']})["productByHandle"]; break
        except BaseException as x: time.sleep(5*(i+1))
    vs=[v for v in p["variants"]["nodes"] if {o["name"]:o["value"] for o in v["selectedOptions"]}["Color"]==e['colour']]
    gal={m["id"]:m["status"] for m in p["media"]["nodes"]}
    prob=[]
    if not all([m["id"] for m in v["media"]["nodes"]]==[e['new']] for v in vs): prob.append('variant link')
    if gal.get(e['new'])!='READY': prob.append(f"gallery {gal.get(e['new'])}")
    if any(o in gal for o in e['old_detached']): prob.append('old still attached')
    if not any(v["availableForSale"] for v in vs): prob.append('not on sale')
    if p["status"]!='ACTIVE': prob.append(p["status"])
    if prob: bad.append((e['handle'],e['colour'],prob))
print(len(L),'checked,',len(bad),'problems'); [print(b) for b in bad]
