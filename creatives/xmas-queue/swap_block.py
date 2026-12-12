"""Swap one person in the live gift line: python3 swap_block.py <old_handle> <new_handle> <cutout.png> <colour> [--run]. Backs up index.json first."""
import sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from shopify_upload_file import gql, upload
old, new, cut, colour = sys.argv[1:5]; RUN = '--run' in sys.argv
here = os.path.dirname(os.path.abspath(__file__))
theme = gql("""{ themes(first:1, roles:[MAIN]){ nodes{ id name } } }""")["themes"]["nodes"][0]
raw = gql("""query($t:ID!){ theme(id:$t){ files(filenames:["templates/index.json"]){ nodes{ body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }""",
          {"t": theme["id"]})["theme"]["files"]["nodes"][0]["body"]["content"]
head, body = (raw.split('*/', 1)[0] + '*/', raw.split('*/', 1)[1]) if raw.lstrip().startswith('/*') else ('', raw)
idx = json.loads(body); sec = idx["sections"]["mk_xmas_queue"]
keys = [k for k, b in sec["blocks"].items() if b["settings"].get("product") == old]
print(theme["name"], "| blocks with", old, ":", keys)
if not keys or not RUN: sys.exit("dry run" if keys else "not found")
bk = os.path.join(here, '..', '..', 'theme', 'backup', f'2026-12-12-xmas-queue-swap-{old}'); os.makedirs(bk, exist_ok=True)
open(os.path.join(bk, 'index.json'), 'w').write(raw)
fid, url = upload(os.path.join(here, 'cutouts', cut), alt=new)
fname = url.split('?')[0].rsplit('/', 1)[1]; print('uploaded', fname)
for k in keys:
    sec["blocks"][k]["settings"].update(product=new, image=f"shopify://shop_images/{fname}", colour=colour, back=False)
M = """mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }"""
print(gql(M, {"t": theme["id"], "f": [{"filename": "templates/index.json", "body": {"type": "TEXT", "value": (head + "\n" if head else "") + json.dumps(idx, indent=2)}}]}))
