#!/usr/bin/env python3
"""
Upload tee mockups (owner-approved 1 Dec 2026) from a plan JSON made by the scratch build:
  [{pid, handle, name (Shopify colour), status: "missing"|"exists, no photo", imgs:[male.jpg, female.jpg]}, ...]

For each job:
  - status "missing": the colour is created as new variants (every size the product sells, price and
    compare-at copied from the same size, print on demand: untracked + CONTINUE).
  - both images are added to the product; the first (male) becomes the image of every size of that colour.
Colours that already have a photo are never touched.

  SHOP=... TOKEN=proxy-injected python3 tee_upload.py plan.json [--only handle1,handle2] [--limit N]         # dry run
  SHOP=... TOKEN=proxy-injected python3 tee_upload.py plan.json ... --run
"""
import json, os, sys, time, mimetypes, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_upload_file import gql, multipart

DRY = "--run" not in sys.argv
args = [a for a in sys.argv[1:] if not a.startswith("--")]
plan = json.load(open(args[0]))
base = os.path.dirname(os.path.abspath(args[0]))
for j in plan: j["imgs"] = [os.path.join(base, f) for f in j["imgs"]]
opt = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
if opt("--only"): plan = [j for j in plan if j["handle"] in opt("--only").split(",")]
if opt("--limit"): plan = plan[:int(opt("--limit"))]

Q = """query($id:ID!){ product(id:$id){ title options{ name values }
  variants(first:100){ nodes{ id price compareAtPrice inventoryPolicy inventoryItem{ tracked } selectedOptions{name value} media(first:1){ nodes{ id } } } } } }"""
so = lambda v: {o["name"]: o["value"] for o in v["selectedOptions"]}

def upload(path, pid, alt):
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

todo = []
for j in plan:
    p = gql(Q, {"id": j["pid"]})["product"]
    vs = [v for v in p["variants"]["nodes"] if so(v).get("Color") == j["name"]]
    if any(v["media"]["nodes"] for v in vs):
        print("has photo now, skip:", p["title"], j["name"]); continue
    onsale = {so(v)["Size"] for v in p["variants"]["nodes"] if v["inventoryPolicy"] == "CONTINUE" or not v["inventoryItem"]["tracked"]}
    sizes = [s for s in next(o["values"] for o in p["options"] if o["name"] == "Size") if s in onsale]  # only sizes on sale
    todo.append((j, p, vs, sizes))
    print(f'{p["title"]:55} {j["name"]:16} {"NEW colour, " + str(len(sizes)) + " sizes" if not vs else str(len(vs)) + " variants"}')
if DRY:
    print(f"\nDRY RUN: {len(todo)} colours. add --run"); sys.exit()

ok = err = 0
for j, p, vs, sizes in todo:
    try:
        if not vs:
            ref = {}
            for v in p["variants"]["nodes"]: ref.setdefault(so(v)["Size"], v)
            any_v = p["variants"]["nodes"][0]
            r = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkCreate(productId:$p, variants:$v){
                       productVariants{ id } userErrors{ field message } } }""",
                    {"p": j["pid"], "v": [{"optionValues": [{"optionName": "Color", "name": j["name"]}, {"optionName": "Size", "name": s}],
                                           "price": ref.get(s, any_v)["price"], "compareAtPrice": ref.get(s, any_v)["compareAtPrice"],
                                           "inventoryPolicy": "CONTINUE", "inventoryItem": {"tracked": False}} for s in sizes]})["productVariantsBulkCreate"]
            if r["userErrors"]: raise RuntimeError(r["userErrors"])
            vids = [v["id"] for v in r["productVariants"]]
        else:
            vids = [v["id"] for v in vs]
        mids = [upload(f, j["pid"], f'{p["title"]} - {j["name"]}') for f in j["imgs"]]
        a = gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){ productVariantAppendMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""",
                {"p": j["pid"], "vm": [{"variantId": v, "mediaIds": [mids[0]]} for v in vids]})["productVariantAppendMedia"]
        if a["userErrors"]: raise RuntimeError(a["userErrors"])
        ok += 1; print("OK ", p["title"], j["name"], flush=True)
    except Exception as e:
        err += 1; print("ERR", p["title"], j["name"], e, flush=True)
print(f"done: {ok} ok, {err} errors")
