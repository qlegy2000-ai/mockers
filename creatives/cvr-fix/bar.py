"""17 Dec (owner OK): announcement bar -> the one live offer. Dry run by default; --run applies. Backup in theme/backup/2026-12-17-bar/."""
import sys, os
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
RUN = '--run' in sys.argv
t = gql("""{ themes(first:1, roles:[MAIN]){ nodes{ id } } }""")["themes"]["nodes"][0]["id"]
raw = gql("""query($t:ID!){ theme(id:$t){ files(filenames:["sections/header-group.json"]){ nodes{ body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }""", {"t": t})["theme"]["files"]["nodes"][0]["body"]["content"]
OLD = 'FREE SHIPPING all over Egypt • Any 2 hoodies/sweatshirts = FREE TEE • 200 EGP off when you post &amp; tag @mockers.eg'
NEW = '4 HOODIES / SWEATSHIRTS FOR THE PRICE OF 3 • Free delivery &amp; cash on delivery all over Egypt • Until 31 Dec'
assert raw.count(OLD) == 1
new = raw.replace(OLD, NEW)
print("new:", NEW)
if not RUN: sys.exit("dry run")
bk = '/home/user/mockers/theme/backup/2026-12-17-bar'; os.makedirs(bk, exist_ok=True)
open(bk + '/header-group.json', 'w').write(raw)
M = """mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }"""
print(gql(M, {"t": t, "f": [{"filename": "sections/header-group.json", "body": {"type": "TEXT", "value": new}}]}))
