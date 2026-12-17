#!/usr/bin/env python3
"""Colour redo: put the new correct-colour photos live.
For each (handle, colour, file): the photo now linked to that colour is swapped for the new one (same gallery
position, same variant links); the old photo is DETACHED (stays in Shopify Files). A colour with no photo
(the 4 LIES tees taken off sale 17 Dec) gets the new photo linked and goes back on sale (untracked + CONTINUE).
  SHOP=... TOKEN=proxy-injected python3 publish.py [--run]"""
import json, os, sys, time
sys.path.insert(0, '/home/user/mockers')
from replace_media_lib import upload
from shopify_upload_file import gql as _gql
def gql(q, v=None):
    for i in range(8):
        try: return _gql(q, v)
        except BaseException as e:
            if 'hrottl' not in str(e): raise
            time.sleep(4 * (i + 1))
    return _gql(q, v)
D = os.path.dirname(os.path.abspath(__file__)); RUN = '--run' in sys.argv
J0 = json.load(open(f'{D}/tees_jobs.json')) + json.load(open(f'{D}/hd_jobs.json')) + json.load(open(f'{D}/lies_jobs.json')) + json.load(open(f'{D}/cod_jobs.json'))
J = list({j[3]: j for j in J0}.values())
ARG=[a for a in sys.argv[1:] if a.endswith('.json')]
if ARG: J = json.load(open(f'{D}/{ARG[0]}'))   # e.g. odd_all_jobs.json   # one job per file (DIVERS White is in tees + cod)
Q = """query($h:String!){ productByHandle(handle:$h){ id title media(first:60){ nodes{ id } }
  variants(first:100){ nodes{ id selectedOptions{name value} inventoryPolicy availableForSale media(first:3){ nodes{ id } } inventoryItem{ id tracked } } } } }"""
log = []
OFF = {v for x in json.load(open('/home/user/mockers/creatives/audit-dec17/fix/manifest.json')) for v in x['variants_off']}
for d, l, col, fn, _ in J:
    h = fn.split('__')[0]; p = gql(Q, {"h": h})["productByHandle"]
    if not p: print("MISSING", h); continue
    vs = [v for v in p["variants"]["nodes"] if {o["name"]: o["value"] for o in v["selectedOptions"]}.get("Color") == col]
    olds = sorted({m["id"] for v in vs for m in v["media"]["nodes"]})
    order = [m["id"] for m in p["media"]["nodes"]]
    sale = any(v["availableForSale"] for v in vs)
    print(f"{h} | {col}: {len(vs)} variants, on sale {sale}, old photos {len(olds)}")
    if not RUN or not vs: continue
    new = upload(f'{D}/new/{fn}', p["id"], p["title"])
    if olds:
        gql("""mutation($p:ID!,$vm:[ProductVariantDetachMediaInput!]!){ productVariantDetachMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""",
            {"p": p["id"], "vm": [{"variantId": v["id"], "mediaIds": [m["id"] for m in v["media"]["nodes"]]} for v in vs if v["media"]["nodes"]]})
    a = gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){ productVariantAppendMedia(productId:$p, variantMedia:$vm){ userErrors{ message } } }""",
            {"p": p["id"], "vm": [{"variantId": v["id"], "mediaIds": [new]} for v in vs]})["productVariantAppendMedia"]
    if a["userErrors"]: print("ERR link", h, a["userErrors"])
    pos = min([order.index(o) for o in olds if o in order], default=len(order))
    gql("""mutation($id:ID!,$m:[MoveInput!]!){ productReorderMedia(id:$id, moves:$m){ mediaUserErrors{ message } } }""",
        {"id": p["id"], "m": [{"id": new, "newPosition": str(pos)}]})
    if olds:
        r = gql("""mutation($f:[FileUpdateInput!]!){ fileUpdate(files:$f){ userErrors{ message } } }""",
                {"f": [{"id": o, "referencesToRemove": [p["id"]]} for o in olds]})["fileUpdate"]
        if r["userErrors"]: print("ERR detach", h, r["userErrors"])
    if not sale:
        vs = [v for v in vs if v['id'] in OFF]   # only what the 17 Dec fix switched off
        for v in vs:
            if v["inventoryItem"]["tracked"]:
                gql("""mutation($id:ID!){ inventoryItemUpdate(id:$id, input:{tracked:false}){ userErrors{message} } }""", {"id": v["inventoryItem"]["id"]})
        gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ userErrors{message} } }""",
            {"p": p["id"], "v": [{"id": v["id"], "inventoryPolicy": "CONTINUE"} for v in vs]})
    log.append(dict(handle=h, colour=col, new=new, old_detached=olds, put_on_sale=not sale, pos=pos))
    json.dump(log, open(f'{D}/'+('publish_log_'+ARG[0] if ARG else 'publish_log.json'), 'w'), indent=1); print("  ok", new)
print("DRY RUN" if not RUN else "done", len(J), "jobs")
