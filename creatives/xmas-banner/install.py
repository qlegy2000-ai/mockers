"""Install the Christmas banner on the live theme. Dry run by default; --run uploads.
Adds sections/mk-xmas-banner.liquid and puts it at the top of the homepage (before mk_hero),
with one block per photo in slides.json. Backs up templates/index.json first."""
import sys, json, os, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from shopify_upload_file import gql
RUN = '--run' in sys.argv
here = os.path.dirname(os.path.abspath(__file__))
theme = gql("""{ themes(first:1, roles:[MAIN]){ nodes{ id name } } }""")["themes"]["nodes"][0]
raw = gql("""query($t:ID!){ theme(id:$t){ files(filenames:["templates/index.json"]){ nodes{ body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }""",
          {"t": theme["id"]})["theme"]["files"]["nodes"][0]["body"]["content"]
bk = os.path.join(here, '..', '..', 'theme', 'backup', '2026-12-12-xmas'); os.makedirs(bk, exist_ok=True)
open(os.path.join(bk, 'index.json'), 'w').write(raw)
head, body = (raw.split('*/', 1)[0] + '*/', raw.split('*/', 1)[1]) if raw.lstrip().startswith('/*') else ('', raw)
idx = json.loads(body)
slides = json.load(open(os.path.join(here, 'slides.json')))
blocks, order = {}, []
for i, s in enumerate(slides):
    k = f"x{i}"; blocks[k] = {"type": "slide", "settings": {"product": s["handle"], "image_number": s["num"]}}; order.append(k)
idx["sections"]["mk_xmas"] = {"type": "mk-xmas-banner", "blocks": blocks, "block_order": order, "settings": {}}
idx["order"] = [o for o in idx["order"] if o != "mk_xmas"]
idx["order"].insert(idx["order"].index("mk_hero"), "mk_xmas")
new_index = (head + "\n" if head else "") + json.dumps(idx, indent=2)
print(theme["name"], "| order:", idx["order"][:4], "| slides:", len(order))
if not RUN: print("dry run: nothing uploaded"); sys.exit()
files = [{"filename": "sections/mk-xmas-banner.liquid", "body": {"type": "TEXT", "value": open(os.path.join(here, 'mk-xmas-banner.liquid')).read()}},
         {"filename": "templates/index.json", "body": {"type": "TEXT", "value": new_index}}]
r = gql("""mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }""",
        {"t": theme["id"], "f": files[:1]}); print(r)
r = gql("""mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }""",
        {"t": theme["id"], "f": files[1:]}); print(r)
