#!/usr/bin/env python3
"""Take specific product/colour pairs off sale (tracked, qty 0, DENY). Reversible.
  SHOP=... TOKEN=proxy-injected python3 tee_offsale_pairs.py pairs.json [--run]   # pairs: [[handle, colour], ...]"""
import json, os, sys, uuid
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_upload_file import gql
DRY = "--run" not in sys.argv
pairs = json.load(open(sys.argv[1]))
Q = """query($h:String!){ productByHandle(handle:$h){ id title variants(first:100){ nodes{ id selectedOptions{name value} inventoryPolicy
  inventoryItem{ id tracked inventoryLevels(first:5){ nodes{ location{ id } } } } } } } }"""
todo = []
for h, col in pairs:
    p = gql(Q, {"h": h})["productByHandle"]
    for v in p["variants"]["nodes"]:
        if {o["name"]: o["value"] for o in v["selectedOptions"]}.get("Color") == col and (v["inventoryPolicy"] != "DENY" or not v["inventoryItem"]["tracked"]):
            todo.append((p, v))
    print(p["title"], col)
print(len(todo), "variants")
if DRY: print("DRY RUN - add --run"); sys.exit()
for p, v in todo:
    inv = v["inventoryItem"]["id"]
    gql("""mutation($id:ID!){ inventoryItemUpdate(id:$id, input:{tracked:true}){ userErrors{message} } }""", {"id": inv})
    for n in v["inventoryItem"]["inventoryLevels"]["nodes"]:
        gql("""mutation($i:InventorySetQuantitiesInput!,$k:String!){ inventorySetQuantities(input:$i) @idempotent(key:$k){ userErrors{message} } }""",
            {"k": str(uuid.uuid4()), "i": {"name": "available", "reason": "correction",
             "quantities": [{"inventoryItemId": inv, "locationId": n["location"]["id"], "quantity": 0, "changeFromQuantity": None}]}})
    r = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ userErrors{message} } }""",
            {"p": p["id"], "v": [{"id": v["id"], "inventoryPolicy": "DENY"}]})["productVariantsBulkUpdate"]
    if r["userErrors"]: print("ERR", p["title"], r["userErrors"])
print("done")
