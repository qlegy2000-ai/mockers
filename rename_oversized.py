#!/usr/bin/env python3
"""Owner 29 Nov 2026: rename '<DESIGN> Hoodie' -> '<DESIGN> Oversized Hoodie' and
'<DESIGN> Sweatshirt' -> '<DESIGN> Oversized Sweatshirt'. Titles only: product type, handles/URLs,
collections and discounts are unchanged.  SHOP=... TOKEN=proxy-injected python3 rename_oversized.py [--run]"""
import sys, os, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_upload_file import gql
DRY = "--run" not in sys.argv
Q = """query($c:String){ products(first:100, after:$c, query:"product_type:Hoodie OR product_type:Sweatshirt"){ pageInfo{hasNextPage endCursor} nodes{ id title productType } } }"""
c = None; plan = []; skip = []
while True:
    r = gql(Q, {"c": c})["products"]
    for p in r["nodes"]:
        t, typ = p["title"], p["productType"]
        if "oversized" in t.lower(): skip.append(t); continue
        new = re.sub(rf"\b{typ}\b\s*$", f"Oversized {typ}", t, flags=re.I)
        if new == t: skip.append(t); continue
        plan.append((p["id"], t, new))
    if not r["pageInfo"]["hasNextPage"]: break
    c = r["pageInfo"]["endCursor"]
for _, a, b in plan[:6]: print(f"  {a!r} -> {b!r}")
print(f"{len(plan)} to rename; skipped {len(skip)}:", skip[:10])
if DRY: print("DRY RUN - add --run"); sys.exit()
for pid, a, b in plan:
    e = gql('mutation($p:ProductUpdateInput!){ productUpdate(product:$p){ userErrors{ message } } }', {"p": {"id": pid, "title": b}})["productUpdate"]["userErrors"]
    if e: print("ERR", a, e)
print("done")
