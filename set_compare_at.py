#!/usr/bin/env python3
"""Owner 29 Nov 2026: keep sale prices (Hoodie 1599, Sweatshirt 1499) and show a 'before' price:
compare-at Hoodie 2150, Sweatshirt 1999, on every variant of every Hoodie/Sweatshirt product.
  SHOP=... TOKEN=proxy-injected python3 set_compare_at.py [--run]"""
import sys, os, collections; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_upload_file import gql
DRY = "--run" not in sys.argv
TARGET = {"Hoodie": ("1599.00", "2150.00"), "Sweatshirt": ("1499.00", "1999.00")}
Q = """query($c:String){ products(first:50, after:$c, query:"product_type:Hoodie OR product_type:Sweatshirt"){ pageInfo{hasNextPage endCursor}
  nodes{ id title productType variants(first:100){ nodes{ id price compareAtPrice } } } } }"""
c = None; plan = []; seen = collections.Counter(); odd = []
while True:
    r = gql(Q, {"c": c})["products"]
    for p in r["nodes"]:
        t = TARGET.get(p["productType"])
        if not t: continue
        ch = []
        for v in p["variants"]["nodes"]:
            seen[(p["productType"], v["price"], v["compareAtPrice"])] += 1
            if float(v["price"]) != float(t[0]): odd.append((p["title"], v["price"]))
            if v["compareAtPrice"] is None or float(v["compareAtPrice"]) != float(t[1]):
                ch.append({"id": v["id"], "compareAtPrice": t[1]})
        if ch: plan.append((p["id"], p["title"], ch))
    if not r["pageInfo"]["hasNextPage"]: break
    c = r["pageInfo"]["endCursor"]
print("current (type, price, compare-at) -> variants:")
for k, n in sorted(seen.items(), key=str): print("  ", k, n)
if odd: print("NOTE variants whose price is not the standard price (left unchanged):", odd[:10], len(odd))
print(f"{len(plan)} products, {sum(len(x[2]) for x in plan)} variants to update")
if DRY: print("DRY RUN - add --run"); sys.exit()
for pid, title, ch in plan:
    e = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ userErrors{ message } } }""",
            {"p": pid, "v": ch})["productVariantsBulkUpdate"]["userErrors"]
    if e: print("ERR", title, e)
print("done")
