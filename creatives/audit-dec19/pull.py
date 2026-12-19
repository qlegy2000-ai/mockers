import sys, json
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
TYPES = ["Hoodie","Sweatshirt","Oversized Heavy Premium","Oversized Light-Soft","Regular Fit T-Shirt"]
Q = """query($q:String!,$c:String){ products(first:50, after:$c, query:$q){ pageInfo{ hasNextPage endCursor } nodes{ id title handle productType
 media(first:40){ nodes{ id alt ... on MediaImage{ image{ url width height } } } }
 variants(first:100){ nodes{ availableForSale selectedOptions{ name value } media(first:1){ nodes{ id } } } } } } }"""
out = []
for t in TYPES:
    c = None
    while True:
        r = gql(Q, {"q": f'product_type:"{t}" AND status:active', "c": c})["products"]
        for p in r["nodes"]:
            if p["productType"] != t: continue
            cols = {}
            for v in p["variants"]["nodes"]:
                col = next((o["value"] for o in v["selectedOptions"] if o["name"] == "Color"), "")
                d = cols.setdefault(col, {"sale": False, "media": set()})
                d["sale"] |= v["availableForSale"]
                for m in v["media"]["nodes"]: d["media"].add(m["id"])
            p["colours"] = {k: {"sale": v["sale"], "media": sorted(v["media"])} for k, v in cols.items()}
            del p["variants"]; out.append(p)
        if not r["pageInfo"]["hasNextPage"]: break
        c = r["pageInfo"]["endCursor"]
json.dump(out, open('products.json', 'w'))
import collections
print(len(out), collections.Counter(p["productType"] for p in out), sum(len(p["media"]["nodes"]) for p in out), "images")
