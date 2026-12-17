#!/usr/bin/env python3
"""Image-audit quick fixes (owner OK 17 Dec 'Run image fixes'):
 1. LIES tees: remove the hollow-letter 1 Dec photos.
 2. Off sale (tracked, qty 0, DENY; reversible): on-sale colours with no photo, the rule-breakers in BREAKS,
    and the LIES colours that lose their only photo.
 3. Galleries: keep cover + the photo(s) linked to each colour still on sale; detach the rest.
Photos are DETACHED from the product with fileUpdate(referencesToRemove), not deleted: they stay in
Shopify Files and can be re-attached. Manifest of every change -> fix/manifest.json.
  SHOP=... TOKEN=proxy-injected python3 fix_dec17.py [--run] [--only handle,...]"""
import json, os, sys, uuid, collections
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql as _gql
import time
def gql(q, v=None):
    for i in range(8):
        try: return _gql(q, v)
        except BaseException as e:
            if 'Throttled' not in str(e) and 'THROTTLED' not in str(e): raise
            time.sleep(4 * (i + 1))
    return _gql(q, v)
D = os.path.dirname(os.path.abspath(__file__))
RUN = '--run' in sys.argv
ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
TYPES = {"Hoodie": "HD", "Sweatshirt": "SW", "Oversized Heavy Premium": "HV", "Oversized Light-Soft": "LS", "Regular Fit T-Shirt": "RF"}
SUF = ['-hoodie', '-sweatshirt', '-oversized-heavy-premium-tshirt', '-oversized-light-soft-tshirt', '-regular-fit-t-shirt']
def design(h):
    for s in SUF:
        if h.endswith(s): return h[:-len(s)]
    return h
LIES = {'46482668028073', '46482668912809', '46482479710377', '46482480103593',
        '46482315903145', '46482315935913', '46482316198057', '46482316230825'}
BREAKS = {('humans', 'HD', 'Offwhite'), ('humans', 'SW', 'Offwhite'), ('natural-stupidity', 'SW', 'Offwhite'),
          ('natural-stupidity', 'HD', 'Offwhite'), ('natural-stupidity', 'LS', 'Pink'), ('veganism', 'HD', 'Iron Grey'),
          ('veganism', 'SW', 'Beetroot Purple'), ('veganism', 'LS', 'Pink'), ('diet-joke', 'LS', 'Pink'),
          ('nudism', 'HV', 'Black'), ('nudism', 'LS', 'Black'), ('fedup', 'HD', 'Purple'), ('fedup', 'SW', 'Beetroot Purple'),
          ('fedup', 'SW', 'Dark Blue'), ('fedup', 'HV', 'Burgundy')}
# owner kept their older Middle Fingers tee photos in the gallery on purpose (12 Dec)
SKIP_CLEAN = {'middle-fingers-oversized-heavy-premium-tshirt', 'middle-fingers-oversized-light-soft-tshirt', 'middle-fingers-regular-fit-t-shirt'}
LEAD = json.load(open('/home/user/mockers/creatives/cvr-fix/backup_17dec.json'))  # products whose cover was moved to 2nd
mid = lambda g: g.split('/')[-1]

Q = """query($q:String!,$c:String){ products(first:10, after:$c, query:$q){ pageInfo{ hasNextPage endCursor } nodes{ id title handle productType
 media(first:60){ nodes{ id alt ... on MediaImage{ image{ url } } } }
 variants(first:100){ nodes{ id availableForSale inventoryPolicy selectedOptions{ name value } media(first:3){ nodes{ id } }
  inventoryItem{ id tracked inventoryLevels(first:2){ nodes{ location{ id } } } } } } } } }"""
P = []
for t in TYPES:
    c = None
    while True:
        r = gql(Q, {"q": f'product_type:"{t}" AND status:active', "c": c})["products"]
        P += [p for p in r["nodes"] if p["productType"] == t and (not ONLY or p["handle"] in ONLY)]
        if not r["pageInfo"]["hasNextPage"]: break
        c = r["pageInfo"]["endCursor"]

plan, stats = [], collections.Counter()
for p in P:
    line, dz = TYPES[p["productType"]], design(p["handle"])
    order = [m["id"] for m in p["media"]["nodes"]]
    cols = {}
    for v in p["variants"]["nodes"]:
        col = next((o["value"] for o in v["selectedOptions"] if o["name"] == "Color"), "")
        d = cols.setdefault(col, {"sale": False, "media": set(), "variants": []})
        d["sale"] |= v["availableForSale"]; d["variants"].append(v)
        d["media"] |= {m["id"] for m in v["media"]["nodes"]}
    off, why = [], {}
    for col, d in cols.items():
        if not d["sale"]: continue
        good = {m for m in d["media"] if mid(m) not in LIES}
        if not d["media"]: why[col] = 'no photo'
        elif (dz, line, col) in BREAKS: why[col] = 'rule break'
        elif not good: why[col] = 'LIES hollow photo'
        if col in why: off.append(col)
    keep_cols = [c for c, d in cols.items() if d["sale"] and c not in off]
    keep = set()
    for c in keep_cols: keep |= cols[c]["media"]
    cover = None
    if p["id"].split('/')[-1] in LEAD:
        cover = LEAD[p["id"].split('/')[-1]]["media"][0]
    elif order:
        cover = order[0]
    if cover and cover in order and mid(cover) not in LIES: keep.add(cover)
    keep = {m for m in keep if mid(m) not in LIES}
    remove = [] if p["handle"] in SKIP_CLEAN else [m for m in order if m not in keep]
    remove += [m for m in order if mid(m) in LIES and m not in remove]
    lies_rm = [m for m in remove if mid(m) in LIES]
    variants = [v for c in off for v in cols[c]["variants"] if v["inventoryPolicy"] != "DENY" or not v["inventoryItem"]["tracked"]]
    if off or remove:
        plan.append(dict(id=p["id"], handle=p["handle"], title=p["title"], off={c: why[c] for c in off}, keep_colours=keep_cols,
                         cover=cover, before=len(order), after=len(order) - len(remove),
                         remove=[{"id": m, "url": next((x["image"] or {}).get("url") for x in p["media"]["nodes"] if x["id"] == m),
                                  "pos": order.index(m)} for m in remove],
                         _variants=variants))
    stats["products"] += 1; stats["off_colours"] += len(off); stats["off_variants"] += len(variants)
    stats["remove_imgs"] += len(remove); stats["lies_imgs"] += len(lies_rm)
    if not keep_cols: stats["no_colour_left"] += 1; print("NO COLOUR LEFT:", p["handle"])
print(dict(stats))
print("off-sale reasons:", collections.Counter(w for x in plan for w in x["off"].values()))
json.dump([{k: v for k, v in x.items() if k != "_variants"} for x in plan], open(f'{D}/plan.json', 'w'), indent=1)
if not RUN: print("DRY RUN - plan in fix/plan.json; add --run"); sys.exit()

done = json.load(open(f'{D}/manifest.json')) if os.path.exists(f'{D}/manifest.json') else []
for x in plan:
    for v in x["_variants"]:
        inv = v["inventoryItem"]["id"]
        gql("""mutation($id:ID!){ inventoryItemUpdate(id:$id, input:{tracked:true}){ userErrors{message} } }""", {"id": inv})
        for n in v["inventoryItem"]["inventoryLevels"]["nodes"]:
            gql("""mutation($i:InventorySetQuantitiesInput!,$k:String!){ inventorySetQuantities(input:$i) @idempotent(key:$k){ userErrors{message} } }""",
                {"k": str(uuid.uuid4()), "i": {"name": "available", "reason": "correction",
                 "quantities": [{"inventoryItemId": inv, "locationId": n["location"]["id"], "quantity": 0, "changeFromQuantity": None}]}})
    if x["_variants"]:
        r = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ userErrors{message} } }""",
                {"p": x["id"], "v": [{"id": v["id"], "inventoryPolicy": "DENY"} for v in x["_variants"]]})["productVariantsBulkUpdate"]
        if r["userErrors"]: print("ERR off", x["handle"], r["userErrors"])
    ids = [m["id"] for m in x["remove"]]
    for i in range(0, len(ids), 25):
        r = gql("""mutation($f:[FileUpdateInput!]!){ fileUpdate(files:$f){ files{ id } userErrors{ field message } } }""",
                {"f": [{"id": m, "referencesToRemove": [x["id"]]} for m in ids[i:i + 25]]})["fileUpdate"]
        if r["userErrors"]: print("ERR media", x["handle"], r["userErrors"])
    done.append({k: v for k, v in x.items() if k != "_variants"} | {"variants_off": [v["id"] for v in x["_variants"]]})
    json.dump(done, open(f'{D}/manifest.json', 'w'), indent=1)
    print("ok", x["handle"], "off", list(x["off"]), "imgs", x["before"], "->", x["after"])
print("done")
