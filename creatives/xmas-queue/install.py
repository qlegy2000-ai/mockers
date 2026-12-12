"""Install the 'Christmas line' section at the top of the live homepage. Dry run by default; --run uploads.
1) uploads the 8 cut-out PNGs to Files, 2) adds sections/mk-xmas-queue.liquid,
3) puts section mk_xmas_queue before mk_hero in templates/index.json (backup first)."""
import sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from shopify_upload_file import gql, upload
RUN = '--run' in sys.argv
here = os.path.dirname(os.path.abspath(__file__))
people = json.load(open(os.path.join(here, 'people.json')))
theme = gql("""{ themes(first:1, roles:[MAIN]){ nodes{ id name } } }""")["themes"]["nodes"][0]
raw = gql("""query($t:ID!){ theme(id:$t){ files(filenames:["templates/index.json"]){ nodes{ body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }""",
          {"t": theme["id"]})["theme"]["files"]["nodes"][0]["body"]["content"]
bk = os.path.join(here, '..', '..', 'theme', 'backup', '2026-12-12-xmas-queue'); os.makedirs(bk, exist_ok=True)
open(os.path.join(bk, 'index.json'), 'w').write(raw)
head, body = (raw.split('*/', 1)[0] + '*/', raw.split('*/', 1)[1]) if raw.lstrip().startswith('/*') else ('', raw)
idx = json.loads(body)
print(theme["name"], "| current order:", idx["order"][:4])
if not RUN:
    print("dry run: would upload", len(people), "cut-outs, the section, and insert mk_xmas_queue before mk_hero"); sys.exit()
blocks, order = {}, []
for i, p in enumerate(people):
    fid, url = upload(os.path.join(here, 'cutouts', p['cut']), alt=p['title'])
    fname = url.split('?')[0].rsplit('/', 1)[1]
    print(p['cut'], '->', fname)
    k = f"q{i}"
    blocks[k] = {"type": "person", "settings": {"product": p["handle"], "image": f"shopify://shop_images/{fname}",
                                                 "colour": p["colour"], "back": bool(p["back"])}}
    order.append(k)
idx["sections"]["mk_xmas_queue"] = {"type": "mk-xmas-queue", "blocks": blocks, "block_order": order, "settings": {}}
idx["order"] = [o for o in idx["order"] if o not in ("mk_xmas_queue", "mk_xmas")]
idx["order"].insert(idx["order"].index("mk_hero"), "mk_xmas_queue")
new_index = (head + "\n" if head else "") + json.dumps(idx, indent=2)
M = """mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }"""
print(gql(M, {"t": theme["id"], "f": [{"filename": "sections/mk-xmas-queue.liquid", "body": {"type": "TEXT", "value": open(os.path.join(here, 'mk-xmas-queue.liquid')).read()}}]}))
print(gql(M, {"t": theme["id"], "f": [{"filename": "templates/index.json", "body": {"type": "TEXT", "value": new_index}}]}))
print("new order:", idx["order"][:4])
