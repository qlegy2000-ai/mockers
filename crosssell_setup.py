#!/usr/bin/env python3
"""Cross-sell setup (owner approved 3 Dec 2026: "connect them, and include them in the offers and proceed").
  1. Bucket hats + duffle bags get product types "Bucket Hat" / "Duffle Bag".
  2. Bucket hats: open stock (untracked + CONTINUE), like the print-on-demand garments (owner: unlimited until told otherwise).
  3. Free-tee offer collection (winter-all-garments, unpublished) also matches Bucket Hat + Duffle Bag, and the
     automatic discount title says so.
  4. Theme: snippets/mk-pairs-with.liquid + a custom_liquid block "mk_pairs_with" right after the buy buttons.
     A backup of templates/product.json is written next to this script's --backup dir.
  SHOP=... TOKEN=proxy-injected python3 crosssell_setup.py            # dry run
  SHOP=... TOKEN=proxy-injected python3 crosssell_setup.py --run"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_upload_file import gql

DRY = "--run" not in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
HATS = ["bad-influence-bucket-hats", "if-lost-bucket-hat", "emotionally-expensive-bucket-hat"]
BAGS = ["a-lot-to-carry-duffle-bag", "return-to-therapist-duffle-bag", "my-shit-together-duffle-bag"]
OFFER_COLL = "gid://shopify/Collection/490842685609"
OFFER_DISC = "gid://shopify/DiscountAutomaticNode/1536636584105"
OFFER_TITLE = "FREE TEE with 2,990+ of hoodies, sweatshirts, hats & duffles"
BLOCK_KEY = "mk_pairs_with"

def prod(h):
    return gql("""query($h:String!){ productByHandle(handle:$h){ id productType variants(first:50){ nodes{ id inventoryPolicy inventoryItem{ id tracked } } } } }""", {"h": h})["productByHandle"]

# 1 + 2
for handles, ptype in ((HATS, "Bucket Hat"), (BAGS, "Duffle Bag")):
    for h in handles:
        p = prod(h)
        todo = [v for v in p["variants"]["nodes"] if ptype == "Bucket Hat" and (v["inventoryPolicy"] != "CONTINUE" or v["inventoryItem"]["tracked"])]
        print(f"{h:38} type {p['productType']!r} -> {ptype!r}; open-stock variants: {len(todo)}")
        if DRY: continue
        r = gql("""mutation($i:ProductInput!){ productUpdate(input:$i){ userErrors{ message } } }""", {"i": {"id": p["id"], "productType": ptype}})
        if r["productUpdate"]["userErrors"]: print("  ERR", r)
        if todo:
            r = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ userErrors{ message } } }""",
                    {"p": p["id"], "v": [{"id": v["id"], "inventoryPolicy": "CONTINUE", "inventoryItem": {"tracked": False}} for v in todo]})
            if r["productVariantsBulkUpdate"]["userErrors"]: print("  ERR", r)

# 3
c = gql("""query($id:ID!){ collection(id:$id){ ruleSet{ appliedDisjunctively rules{ column relation condition } } } }""", {"id": OFFER_COLL})["collection"]
rules = [{k: r[k] for k in ("column", "relation", "condition")} for r in c["ruleSet"]["rules"]]
for t in ("Bucket Hat", "Duffle Bag"):
    if not any(r["condition"] == t for r in rules): rules.append({"column": "TYPE", "relation": "EQUALS", "condition": t})
print("offer collection rules:", [r["condition"] for r in rules])
print("offer title ->", OFFER_TITLE)
if not DRY:
    r = gql("""mutation($i:CollectionInput!){ collectionUpdate(input:$i){ userErrors{ message } } }""",
            {"i": {"id": OFFER_COLL, "ruleSet": {"appliedDisjunctively": True, "rules": rules}}})
    print("  collection", r["collectionUpdate"]["userErrors"] or "ok")
    r = gql("""mutation($id:ID!,$d:DiscountAutomaticBxgyInput!){ discountAutomaticBxgyUpdate(id:$id, automaticBxgyDiscount:$d){ userErrors{ message } } }""",
            {"id": OFFER_DISC, "d": {"title": OFFER_TITLE}})
    print("  discount", r["discountAutomaticBxgyUpdate"]["userErrors"] or "ok")

# 4
theme = gql("""{ themes(first:1, roles:[MAIN]){ nodes{ id name } } }""")["themes"]["nodes"][0]
cur = gql("""query($t:ID!){ theme(id:$t){ files(filenames:["templates/product.json"]){ nodes{ body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }""",
          {"t": theme["id"]})["theme"]["files"]["nodes"][0]["body"]["content"]
m = re.match(r"\s*/\*.*?\*/\s*", cur, re.S); head = m.group(0) if m else ""
tpl = json.loads(cur[len(head):])
mp = next(s for s in tpl["sections"].values() if s["type"] == "main-product")
if BLOCK_KEY not in mp["blocks"]:
    mp["blocks"][BLOCK_KEY] = {"type": "custom_liquid", "settings": {"custom_liquid": "{% render 'mk-pairs-with', product: product %}"}}
    mp["block_order"].insert(mp["block_order"].index("buy_buttons") + 1, BLOCK_KEY)
print("theme", theme["name"], "block order:", mp["block_order"])
if not DRY:
    bdir = os.path.join(HERE, "theme", "backup"); os.makedirs(bdir, exist_ok=True)
    open(os.path.join(bdir, "product.json.before_pairs_with"), "w").write(cur)
    snippet = open(os.path.join(HERE, "theme", "snippets", "mk-pairs-with.liquid")).read()
    r = gql("""mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }""",
            {"t": theme["id"], "f": [{"filename": "snippets/mk-pairs-with.liquid", "body": {"type": "TEXT", "value": snippet}},
                                     {"filename": "templates/product.json", "body": {"type": "TEXT", "value": head + json.dumps(tpl, indent=2)}}]})
    print("  theme", r["themeFilesUpsert"])
print("DRY RUN - add --run" if DRY else "done")
