#!/usr/bin/env python3
"""Replace product images in place: upload the new file, give it the old image's gallery position and
variant links, then delete the old image.
Input JSON: [[product_gid, old_media_gid, local_file], ...]
  SHOP=... TOKEN=proxy-injected python3 replace_media.py jobs.json          # dry run
  SHOP=... TOKEN=proxy-injected python3 replace_media.py jobs.json --run"""
import json, mimetypes, os, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_upload_file import gql, multipart

DRY = "--run" not in sys.argv
jobs = json.load(open(sys.argv[1]))
Q = """query($id:ID!){ product(id:$id){ title media(first:100){ nodes{ id } }
  variants(first:100){ nodes{ id media(first:5){ nodes{ id } } } } } }"""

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

ok = err = 0
for pid, old, path in jobs:
    p = gql(Q, {"id": pid})["product"]
    order = [m["id"] for m in p["media"]["nodes"]]
    if old not in order: print("old image gone, skip", p["title"], path); continue
    pos = order.index(old)
    vids = [v["id"] for v in p["variants"]["nodes"] if any(m["id"] == old for m in v["media"]["nodes"])]
    print(f'{p["title"]:45} pos {pos} variants {len(vids)} <- {os.path.basename(path)}')
    if DRY: continue
    try:
        new = upload(path, pid, p["title"])
        if vids:
            gql("""mutation($p:ID!,$vm:[ProductVariantDetachMediaInput!]!){ productVariantDetachMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""",
                {"p": pid, "vm": [{"variantId": v, "mediaIds": [old]} for v in vids]})
            a = gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){ productVariantAppendMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""",
                    {"p": pid, "vm": [{"variantId": v, "mediaIds": [new]} for v in vids]})["productVariantAppendMedia"]
            if a["userErrors"]: raise RuntimeError(a["userErrors"])
        gql("""mutation($id:ID!,$m:[MoveInput!]!){ productReorderMedia(id:$id, moves:$m){ mediaUserErrors{ message } } }""",
            {"id": pid, "m": [{"id": new, "newPosition": str(pos)}]})
        gql("""mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p, mediaIds:$m){ deletedMediaIds } }""", {"p": pid, "m": [old]})
        ok += 1
    except Exception as e:
        err += 1; print("ERR", p["title"], e)
print(f"{'DRY RUN: ' if DRY else ''}{len(jobs)} jobs, {ok} replaced, {err} errors")
