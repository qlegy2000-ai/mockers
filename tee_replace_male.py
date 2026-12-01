#!/usr/bin/env python3
"""Replace male mockups that tee_upload.py uploaded earlier (matched by file name in the image URL, so the
owner's own photos are never touched). Same plan JSON as tee_upload.py.
  SHOP=... TOKEN=proxy-injected python3 tee_replace_male.py plan.json [--fit regular] [--run]"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_upload_file import gql
import importlib.util
DRY = "--run" not in sys.argv
plan = json.load(open(sys.argv[1])); base = os.path.dirname(os.path.abspath(sys.argv[1]))
fit = sys.argv[sys.argv.index("--fit") + 1] if "--fit" in sys.argv else None
sys.argv = [sys.argv[0], sys.argv[1]]            # tee_upload's upload() only
spec = importlib.util.spec_from_file_location("tu", os.path.join(os.path.dirname(os.path.abspath(__file__)), "tee_upload.py"))
src = open(spec.origin).read().split("todo = []")[0]; tu = {"__file__": spec.origin}; exec(src, tu)
Q = """query($id:ID!){ product(id:$id){ title media(first:100){ nodes{ id ... on MediaImage{ image{ url } } } }
  variants(first:100){ nodes{ id selectedOptions{name value} media(first:5){ nodes{ id } } } } } }"""
n = 0
for j in plan:
    if fit and j["fit"] != fit: continue
    p = gql(Q, {"id": j["pid"]})["product"]
    stem = f'{j["handle"]}_{j["code"]}_M'
    old = [m["id"] for m in p["media"]["nodes"] if m.get("image") and stem in m["image"]["url"]]
    if not old: continue
    n += 1; print("replace", p["title"], j["name"], len(old))
    if DRY: continue
    new = tu["upload"](os.path.join(base, j["imgs"][0]) if not os.path.isabs(j["imgs"][0]) else j["imgs"][0], j["pid"], f'{p["title"]} - {j["name"]}')
    vs = [v for v in p["variants"]["nodes"] if {o["name"]: o["value"] for o in v["selectedOptions"]}.get("Color") == j["name"]]
    det = [{"variantId": v["id"], "mediaIds": [x["id"] for x in v["media"]["nodes"]]} for v in vs if v["media"]["nodes"]]
    if det: gql("""mutation($p:ID!,$vm:[ProductVariantDetachMediaInput!]!){ productVariantDetachMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""", {"p": j["pid"], "vm": det})
    a = gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){ productVariantAppendMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""",
            {"p": j["pid"], "vm": [{"variantId": v["id"], "mediaIds": [new]} for v in vs]})["productVariantAppendMedia"]
    if a["userErrors"]: print("  ERR", a["userErrors"]); continue
    gql("""mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p, mediaIds:$m){ deletedMediaIds } }""", {"p": j["pid"], "m": old})
print(n, "colours", "(dry run)" if DRY else "replaced")
