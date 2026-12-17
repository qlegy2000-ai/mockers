import sys,json; sys.path.insert(0,'/home/user/mockers')
from shopify_upload_file import gql
D=['devil-inside','led-zep','humans','lies','national-psychotic','paranoid','reality-called','stranger-shit','sorry-princess','stoned']
SUF={'HV':'oversized-heavy-premium-tshirt','LS':'oversized-light-soft-tshirt','RF':'regular-fit-t-shirt','HD':'hoodie','SW':'sweatshirt'}
Q="""query($h:String!){ productByHandle(handle:$h){ title variants(first:100){ nodes{ selectedOptions{name value} availableForSale media(first:1){ nodes{ ... on MediaImage{ image{ url } } } } } } } }"""
out={}
for d in D:
  for l,s in SUF.items():
    p=gql(Q,{"h":f"{d}-{s}"})["productByHandle"]
    if not p: continue
    cols={}
    for v in p["variants"]["nodes"]:
      if not v["availableForSale"]: continue
      c={o["name"]:o["value"] for o in v["selectedOptions"]}["Color"]
      m=v["media"]["nodes"]; cols[c]=m[0]["image"]["url"] if m else None
    out[f"{d}|{l}"]=cols; print(d,l,{k:(u or '')[-50:] for k,u in cols.items()})
json.dump(out,open('odd_scan.json','w'),indent=1)
