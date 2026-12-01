#!/usr/bin/env python3
"""Take tee colours the owner doesn't stock off sale (owner 1 Dec 2026). Reversible:
variant -> tracked, qty 0, policy DENY. Nothing is deleted.
  SHOP=... TOKEN=proxy-injected python3 tee_colour_offsale.py        # dry run
  SHOP=... TOKEN=proxy-injected python3 tee_colour_offsale.py --run"""
import os, sys, uuid
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_upload_file import gql
from collections import Counter
DRY = "--run" not in sys.argv
ALLOWED = {"Regular Fit T-Shirt": {"Black", "White", "Aegean Blue", "Burgundy"},
           "Oversized Heavy Premium": {"White", "Black", "Dark Green", "Royal Dark Green", "Burgundy", "Beetroot Purple"},
           "Oversized Light-Soft": {"White", "Black", "Burgundy", "Pink", "Aegean Blue"}}
Q = """query($c:String,$q:String){ products(first:50, after:$c, query:$q){ pageInfo{hasNextPage endCursor}
 nodes{ id title productType variants(first:100){ nodes{ id title selectedOptions{name value} inventoryPolicy
  inventoryItem{ id tracked inventoryLevels(first:5){ nodes{ location{ id } } } } } } } } }"""
todo = []
live = {}
for t, ok in ALLOWED.items():
    c = None
    while True:
        d = gql(Q, {"c": c, "q": f"product_type:'{t}'"})["products"]
        for p in d["nodes"]:
            if p["productType"] != t: continue
            for v in p["variants"]["nodes"]:
                col = {o["name"]: o["value"] for o in v["selectedOptions"]}.get("Color")
                live[p["id"]] = (p["title"], live.get(p["id"], (0, 0))[1] + (col in ok))
                if col not in ok and (v["inventoryPolicy"] != "DENY" or not v["inventoryItem"]["tracked"]):
                    todo.append((t, p, v, col))
        if not d["pageInfo"]["hasNextPage"]: break
        c = d["pageInfo"]["endCursor"]
print(Counter(f"{t} / {col}" for t, _, _, col in todo))
print(len(todo), "variants to take off sale")
empty = [t for t, n in live.values() if n == 0]
print(len(live), "products;", len(empty), "would have NO colour left on sale:", empty[:40])
if DRY: print("DRY RUN - add --run"); sys.exit()
locs = [n["id"] for n in gql("{ locations(first:10){ nodes{ id } } }")["locations"]["nodes"]]
err = 0
for t, p, v, col in todo:
    inv = v["inventoryItem"]["id"]
    gql("""mutation($id:ID!){ inventoryItemUpdate(id:$id, input:{tracked:true}){ userErrors{message} } }""", {"id": inv})
    for L in [n["location"]["id"] for n in v["inventoryItem"]["inventoryLevels"]["nodes"]] or locs:
        gql("""mutation($i:InventorySetQuantitiesInput!,$k:String!){ inventorySetQuantities(input:$i) @idempotent(key:$k){ userErrors{message} } }""",
            {"k": str(uuid.uuid4()), "i": {"name": "available", "reason": "correction",
             "quantities": [{"inventoryItemId": inv, "locationId": L, "quantity": 0, "changeFromQuantity": None}]}})
    r = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ userErrors{message} } }""",
            {"p": p["id"], "v": [{"id": v["id"], "inventoryPolicy": "DENY"}]})["productVariantsBulkUpdate"]
    if r["userErrors"]: err += 1; print("ERR", p["title"], v["title"], r["userErrors"])
print("done, errors:", err)
