"""19 Dec (owner 'Apply cart fixes'): install snippets/mk-cart-fix.liquid + render it in layout/theme.liquid.
Dry run by default; --run applies. Backup theme/backup/2026-12-19-cart-fix/theme.liquid. Rollback: upload that backup."""
import sys, os
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
RUN = '--run' in sys.argv
t = gql("{ themes(first:1, roles:[MAIN]){ nodes{ id } } }")["themes"]["nodes"][0]["id"]
raw = gql('query($t:ID!){ theme(id:$t){ files(filenames:["layout/theme.liquid"]){ nodes{ body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }', {"t": t})["theme"]["files"]["nodes"][0]["body"]["content"]
ANCHOR = "    {% render 'mk-intl-cod-notice' %}\n"
assert raw.count(ANCHOR) == 1 and 'mk-cart-fix' not in raw
new = raw.replace(ANCHOR, ANCHOR + "    {% render 'mk-cart-fix' %}\n")
snip = open('/home/user/mockers/creatives/cart-fix/mk-cart-fix.liquid').read()
print("theme.liquid +1 line; snippet", len(snip), "chars")
if not RUN: sys.exit("dry run")
bk = '/home/user/mockers/theme/backup/2026-12-19-cart-fix'; os.makedirs(bk, exist_ok=True)
open(bk + '/theme.liquid', 'w').write(raw)
M = """mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }"""
print(gql(M, {"t": t, "f": [{"filename": "snippets/mk-cart-fix.liquid", "body": {"type": "TEXT", "value": snip}}]}))
print(gql(M, {"t": t, "f": [{"filename": "layout/theme.liquid", "body": {"type": "TEXT", "value": new}}]}))
