#!/usr/bin/env python3
"""Create one new design on all five garment lines as DRAFT products, built like the existing catalogue
(same title pattern, handles, tags, custom.* metafields, prices, sizes, SKUs, untracked + CONTINUE), with
the square cover first and the mockups made by new_design_mockups.py attached per colour (variant image =
the first/male photo). custom.sibling_styles links the 5 products (cheapest first). Nothing is published:
the owner reviews the drafts first.
  SHOP=... TOKEN=proxy-injected python3 create_design_all_lines.py <design-id> "<DESIGN TITLE>" <cover.png> <mockups.json>          # dry run
  ... --run"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_upload_file import gql
from optimize_catalog import PRICE_BOOK, GARMENT_SIZES
DRY = "--run" not in sys.argv
D, TITLE, COVER, MJ = [a for a in sys.argv[1:] if not a.startswith("--")]
mock = json.load(open(MJ))
NAME = {"Black": "Black", "Offwhite": "Offwhite", "Purple": "Purple", "IronGrey": "Iron Grey", "AegeanBlue": "Aegean Blue",
        "DarkBlue": "Dark Blue", "BeetrootPurple": "Beetroot Purple", "White": "White", "Burgundy": "Burgundy", "Pink": "Pink"}
CODE = {"Black": "BLK", "Offwhite": "OFW", "Purple": "PUR", "Iron Grey": "IGY", "Aegean Blue": "AEG", "Dark Green": "DGN",
        "Dark Blue": "DBL", "Beetroot Purple": "BPR", "White": "WHT", "Burgundy": "BRG", "Pink": "PNK", "Royal Dark Green": "RDG"}
# line -> (productType, title suffix, handle suffix, sku abbr, season, tag style, Dark Green name)
LINE = {"regular": ("Regular Fit T-Shirt", "Regular Fit T-Shirt", "regular-fit-t-shirt", "RFT", "summer", "regular-fit-t-shirt", None),
        "light": ("Oversized Light-Soft", "Oversized Light-Soft T-Shirt", "oversized-light-soft-tshirt", "OLS", "summer", "oversized-light-soft", None),
        "heavy": ("Oversized Heavy Premium", "Oversized Heavy Premium T-Shirt", "oversized-heavy-premium-tshirt", "OHP", "summer", "oversized-heavy-premium", "Royal Dark Green"),
        "Sweatshirt": ("Sweatshirt", "Oversized Sweatshirt", "sweatshirt", "SWT", "winter", "sweatshirt", "Dark Green"),
        "Hoodie": ("Hoodie", "Oversized Hoodie", "hoodie", "HOD", "winter", "hoodie", None)}
BODY = ('<p>"Warning: Wearing this may result in excessive laughter, envy, and compliments. '
        'Handle with sarcasm and be prepared for a surge in attention."</p>')
base = os.path.dirname(os.path.abspath(MJ))
plan = []
for line in LINE:
    pt, tsuf, hsuf, abbr, season, tstyle, dg = LINE[line]
    cols = [(NAME.get(c) or dg, [os.path.join(base, os.path.basename(f)) for f in fs]) for l, c, fs, st in mock if l == line and fs]
    if not cols: continue  # design not offered on this line
    h = f"{D}-{hsuf}"
    if gql('query($h:String!){ productByHandle(handle:$h){ id } }', {"h": h})["productByHandle"]:
        print("exists, skip", h); continue
    plan.append(dict(line=line, pt=pt, title=f"{TITLE} {tsuf}", handle=h, abbr=abbr, season=season, tstyle=tstyle, cols=cols,
                     sizes=GARMENT_SIZES[pt], price=PRICE_BOOK[pt]))
for p in plan:
    print(f'{p["handle"]:48} "{p["title"]}" {len(p["cols"])} colours {[c for c, _ in p["cols"]]} x {p["sizes"]} EGP {p["price"]} '
          f'images {1 + sum(len(f) for _, f in p["cols"])}  DRAFT')
if DRY: print("\nDRY RUN, add --run"); sys.exit()

M_CREATE = """mutation($product: ProductCreateInput!){ productCreate(product:$product){ product{ id variants(first:1){ nodes{ id } } } userErrors{ field message } } }"""
created = {}
import mimetypes, time, urllib.request
from shopify_upload_file import multipart
def upload(path, pid, alt):
    """staged upload + productCreateMedia (same as tee_upload.py), waits for READY"""
    name = os.path.basename(path); data = open(path, "rb").read(); ctype = mimetypes.guess_type(name)[0]
    t = gql("""mutation($i:[StagedUploadInput!]!){ stagedUploadsCreate(input:$i){ stagedTargets{ url resourceUrl parameters{name value} } } }""",
            {"i": [{"resource": "PRODUCT_IMAGE", "filename": name, "mimeType": ctype, "httpMethod": "POST", "fileSize": str(len(data))}]})["stagedUploadsCreate"]["stagedTargets"][0]
    body, ct = multipart([(x["name"], x["value"]) for x in t["parameters"]], name, data, ctype)
    urllib.request.urlopen(urllib.request.Request(t["url"], body, {"Content-Type": ct}))
    r = gql("""mutation($p:ID!,$m:[CreateMediaInput!]!){ productCreateMedia(productId:$p, media:$m){ media{ id } mediaUserErrors{ message } } }""",
            {"p": pid, "m": [{"originalSource": t["resourceUrl"], "mediaContentType": "IMAGE", "alt": alt}]})["productCreateMedia"]
    if r["mediaUserErrors"]: raise RuntimeError(r["mediaUserErrors"])
    mid = r["media"][0]["id"]
    for _ in range(60):
        st = gql('query($id:ID!){ node(id:$id){ ... on MediaImage { status } } }', {"id": mid})["node"]["status"]
        if st in ("READY", "FAILED"): break
        time.sleep(2)
    if st != "READY": raise RuntimeError(f"media {st}")
    return mid
for p in plan:
    price, cmp_ = p["price"]
    tags = sorted({f"design:{D}", TITLE.lower(), f"season:{p['season']}", f"style:{p['tstyle']}", p["tstyle"]} |
                  ({f"Oversized {p['pt']}"} if p["season"] == "winter" else set()))
    r = gql(M_CREATE, {"product": {"handle": p["handle"], "title": p["title"], "descriptionHtml": BODY, "vendor": "Mockers",
        "productType": p["pt"], "tags": tags, "status": "DRAFT",
        "metafields": [{"namespace": "custom", "key": k, "type": "single_line_text_field", "value": v}
                       for k, v in (("design_id", D), ("design_title", TITLE), ("style", p["pt"]), ("season", p["season"]))],
        "productOptions": [{"name": "Color", "values": [{"name": c} for c, _ in p["cols"]]},
                           {"name": "Size", "values": [{"name": s} for s in p["sizes"]]}]}})["productCreate"]
    if r["userErrors"]: print("FAILED", p["handle"], r["userErrors"]); continue
    pid = r["product"]["id"]; seed_id = r["product"]["variants"]["nodes"][0]["id"]
    def v(c, z):
        return {"optionValues": [{"optionName": "Color", "name": c}, {"optionName": "Size", "name": z}],
                "price": price, "compareAtPrice": cmp_, "inventoryPolicy": "CONTINUE",
                "inventoryItem": {"sku": f"MK-{p['abbr']}-{D.upper()}-{CODE[c]}-{z}", "tracked": False, "requiresShipping": True},
                "metafields": [{"namespace": "custom", "key": "blank_sku", "type": "single_line_text_field", "value": f"{p['abbr']}-{CODE[c]}-{z}"}]}
    allv = [(c, z) for c, _ in p["cols"] for z in p["sizes"]]
    vr = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkCreate(productId:$p, variants:$v){ userErrors{ message } } }""",
             {"p": pid, "v": [v(c, z) for c, z in allv[1:]]})["productVariantsBulkCreate"]
    if vr["userErrors"]: print("FAILED variants", p["handle"], vr["userErrors"]); continue
    s = v(*allv[0]); s.pop("optionValues"); s["id"] = seed_id
    ur = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ userErrors{ message } } }""",
             {"p": pid, "v": [s]})["productVariantsBulkUpdate"]
    if ur["userErrors"]: print("FAILED seed", p["handle"], ur["userErrors"]); continue
    upload(COVER, pid, f'{p["title"]}')
    vs = gql("""query($id:ID!){ product(id:$id){ variants(first:100){ nodes{ id selectedOptions{ name value } } } } }""", {"id": pid})["product"]["variants"]["nodes"]
    for c, files in p["cols"]:
        mids = [upload(f, pid, f'{p["title"]} - {c}') for f in files]
        ids = [x["id"] for x in vs if {o["name"]: o["value"] for o in x["selectedOptions"]}["Color"] == c]
        a = gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){ productVariantAppendMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""",
                {"p": pid, "vm": [{"variantId": i, "mediaIds": [mids[0]]} for i in ids]})["productVariantAppendMedia"]
        if a["userErrors"]: print("variant media", p["handle"], c, a["userErrors"])
    created[p["line"]] = pid; print("created DRAFT", p["handle"], pid, flush=True)
order = [created[l] for l in ("regular", "light", "heavy", "Sweatshirt", "Hoodie") if l in created]
for pid in order:
    gql("""mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){ userErrors{ message } } }""",
        {"m": [{"ownerId": pid, "namespace": "custom", "key": "sibling_styles", "type": "list.product_reference", "value": json.dumps(order)}]})
print(f"{len(created)} DRAFT products created, siblings linked.")
