"""Gift line v2 (13 Dec): owner's 9 real model photos + ONE offer (4 for the price of 3). Dry run by default; --run applies.
Backs up index.json, uploads cut-outs, replaces all person blocks, new section defaults carry ONE offer (row 1), delivery + COD rows Egypt-only."""
import sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from shopify_upload_file import gql, upload
RUN = '--run' in sys.argv
here = os.path.dirname(os.path.abspath(__file__))
people = json.load(open(os.path.join(here, 'people.json')))
theme = gql("""{ themes(first:1, roles:[MAIN]){ nodes{ id name } } }""")["themes"]["nodes"][0]
raw = gql("""query($t:ID!){ theme(id:$t){ files(filenames:["templates/index.json"]){ nodes{ body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }""",
          {"t": theme["id"]})["theme"]["files"]["nodes"][0]["body"]["content"]
head, body = (raw.split('*/', 1)[0] + '*/', raw.split('*/', 1)[1]) if raw.lstrip().startswith('/*') else ('', raw)
idx = json.loads(body); sec = idx["sections"]["mk_xmas_queue"]
print(theme["name"], "| current settings:", json.dumps(sec["settings"], ensure_ascii=False))
print("current people:", [b["settings"].get("product") for b in sec["blocks"].values()])
NEW = {"kicker": "Now serving · 4 for the price of 3 · until 31 Dec", "r1_l": "4 hoodies / sweatshirts", "r1_v": "Price of 3",
       "r2_l": "", "r2_v": "", "note": "Mix any designs. Until 31 Dec. Applied automatically at checkout."}
print("new settings:", NEW); print("new people:", [p["handle"] for p in people])
if not RUN: sys.exit("dry run")
bk = os.path.join(here, '..', '..', 'theme', 'backup', '2026-12-13-xmas-queue-v2'); os.makedirs(bk, exist_ok=True)
open(os.path.join(bk, 'index.json'), 'w').write(raw)
blocks, order = {}, []
for i, p in enumerate(people):
    fid, url = upload(os.path.join(here, 'cutouts', p['cut']), alt=p['title'])
    fname = url.split('?')[0].rsplit('/', 1)[1]; print(p['cut'], '->', fname)
    k = f"o{i}"; order.append(k)
    blocks[k] = {"type": "person", "settings": {"product": p["handle"], "image": f"shopify://shop_images/{fname}", "colour": p["colour"], "back": bool(p["back"])}}
sec["blocks"], sec["block_order"] = blocks, order
# section settings stay {} : the new liquid defaults carry the single offer
M = """mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }"""
print(gql(M, {"t": theme["id"], "f": [{"filename": "sections/mk-xmas-queue.liquid", "body": {"type": "TEXT", "value": open(os.path.join(here, 'mk-xmas-queue.liquid')).read()}}]}))
print(gql(M, {"t": theme["id"], "f": [{"filename": "templates/index.json", "body": {"type": "TEXT", "value": (head + "\n" if head else "") + json.dumps(idx, indent=2, ensure_ascii=False)}}]}))
