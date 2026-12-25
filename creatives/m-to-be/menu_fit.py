"""25 Dec: make the main menu fit on one line with the new 'M to Be Bulk Orders' link.
Appends a small <style> to snippets/mk-cart-fix.liquid (already rendered on every page). Dry run by default; --run applies.
Backup theme/backup/2026-12-25-m-to-be/mk-cart-fix.liquid. Rollback: upload that backup."""
import sys, os
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
RUN = '--run' in sys.argv
CSS = """
{%- comment -%} 25 Dec: main menu fits on one line with 'M to Be Bulk Orders' {%- endcomment -%}
<style>
@media (min-width:1366px) and (max-width:1599px){.m-menu .m-menu__link--main{padding-left:7px;padding-right:7px;font-size:13px}}
@media (min-width:1025px) and (max-width:1365px){.m-menu .m-menu__link--main{padding-left:5px;padding-right:5px;font-size:12px}}
</style>
"""
t = gql("{ themes(first:1, roles:[MAIN]){ nodes{ id } } }")["themes"]["nodes"][0]["id"]
raw = gql('query($t:ID!){ theme(id:$t){ files(filenames:["snippets/mk-cart-fix.liquid"]){ nodes{ body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }', {"t": t})["theme"]["files"]["nodes"][0]["body"]["content"]
assert 'M to Be Bulk Orders' not in raw
print("snippet", len(raw), "->", len(raw + CSS))
if not RUN: sys.exit("dry run")
bk = '/home/user/mockers/theme/backup/2026-12-25-m-to-be'; os.makedirs(bk, exist_ok=True)
open(bk + '/mk-cart-fix.liquid', 'w').write(raw)
M = """mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }"""
print(gql(M, {"t": t, "f": [{"filename": "snippets/mk-cart-fix.liquid", "body": {"type": "TEXT", "value": raw + CSS}}]}))
open('/home/user/mockers/creatives/cart-fix/mk-cart-fix.liquid', 'w').write(raw + CSS)
