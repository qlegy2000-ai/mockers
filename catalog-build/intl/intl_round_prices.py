"""Gulf + Europe price lists: fixed prices = Egypt price x 1.40 rounded to the nearest number ending in 9
(owner 6 Dec). Compare-at the same way. Variants without a fixed price (e.g. added later) fall back to the
list's +40% adjustment, so re-run this after adding products. Dry run unless --run."""
import os, json, sys, urllib.request, collections
RUN = "--run" in sys.argv
def gql(q, v=None):
    r = urllib.request.Request(f"https://{os.environ['SHOP']}/admin/api/2026-07/graphql.json", data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"Content-Type": "application/json", "X-Shopify-Access-Token": os.environ["TOKEN"]})
    d = json.load(urllib.request.urlopen(r))
    if d.get("errors"): print("ERR", d["errors"])
    return d.get("data")
def r9(x): return int(round((x + 1) / 10.0)) * 10 - 1
vs, cur = [], None
while True:
    d = gql('query($c:String){productVariants(first:250,after:$c,query:"product_status:active"){pageInfo{hasNextPage endCursor} nodes{id price compareAtPrice}}}', {"c": cur})["productVariants"]
    vs += d["nodes"]
    if not d["pageInfo"]["hasNextPage"]: break
    cur = d["pageInfo"]["endCursor"]
items = []
for v in vs:
    p = float(v["price"]); it = {"variantId": v["id"], "price": {"amount": str(r9(p * 1.4)), "currencyCode": "EGP"}}
    if v["compareAtPrice"] and float(v["compareAtPrice"]) > p: it["compareAtPrice"] = {"amount": str(r9(float(v["compareAtPrice"]) * 1.4)), "currencyCode": "EGP"}
    items.append(it)
ex = collections.Counter((v["price"], i["price"]["amount"], (i.get("compareAtPrice") or {}).get("amount")) for v, i in zip(vs, items))
print(len(items), "variants; price -> intl (compare-at):"); [print("  ", k, n) for k, n in ex.most_common(12)]
pls = [p for p in gql('{priceLists(first:20){nodes{id name}}}')["priceLists"]["nodes"] if p["name"] in ("Gulf", "Europe")]
for pl in pls:
    print(("RUN " if RUN else "DRY ") + pl["name"])
    if not RUN: continue
    bad = 0
    for i in range(0, len(items), 250):
        d = gql('mutation($id:ID!,$p:[PriceListPriceInput!]!){priceListFixedPricesAdd(priceListId:$id,prices:$p){prices{price{amount}} userErrors{message}}}', {"id": pl["id"], "p": items[i:i + 250]})
        e = d["priceListFixedPricesAdd"]["userErrors"] if d else ["no data"]
        if e: bad += 1; print("   ERR", e[:2])
    print("   done, batches with errors:", bad)
