#!/usr/bin/env python3
"""Put product/colour pairs back on sale (print on demand: untracked + CONTINUE). Reverse of tee_offsale_pairs.py.
  SHOP=... TOKEN=proxy-injected python3 tee_onsale_pairs.py pairs.json [--run]"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_upload_file import gql
DRY = "--run" not in sys.argv
Q = """query($h:String!){ productByHandle(handle:$h){ id title variants(first:100){ nodes{ id selectedOptions{name value} inventoryPolicy inventoryItem{ id tracked } } } } }"""
todo = []
for h, col in json.load(open(sys.argv[1])):
    p = gql(Q, {"h": h})["productByHandle"]
    todo += [(p, v) for v in p["variants"]["nodes"] if {o["name"]: o["value"] for o in v["selectedOptions"]}.get("Color") == col
             and (v["inventoryPolicy"] != "CONTINUE" or v["inventoryItem"]["tracked"])]
    print(p["title"], col)
print(len(todo), "variants")
if DRY: print("DRY RUN - add --run"); sys.exit()
for p, v in todo:
    gql("""mutation($id:ID!){ inventoryItemUpdate(id:$id, input:{tracked:false}){ userErrors{message} } }""", {"id": v["inventoryItem"]["id"]})
    r = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ userErrors{message} } }""",
            {"p": p["id"], "v": [{"id": v["id"], "inventoryPolicy": "CONTINUE"}]})["productVariantsBulkUpdate"]
    if r["userErrors"]: print("ERR", p["title"], r["userErrors"])
print("done")
