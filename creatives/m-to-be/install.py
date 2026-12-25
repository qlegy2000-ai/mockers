"""M to Be bulk-order page. Step 1 (--run): upload section + template, create page /pages/m-to-be (not in the menu).
Step 2 (--menu --run): add 'M to Be Bulk Orders' to main-menu after Accessories (backup theme/backup/2026-12-25-m-to-be/)."""
import sys, os, json
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
RUN = '--run' in sys.argv; D = os.path.dirname(os.path.abspath(__file__))
t = gql("{ themes(first:1, roles:[MAIN]){ nodes{ id } } }")["themes"]["nodes"][0]["id"]
if '--menu' not in sys.argv:
    files = [{"filename": "sections/mk-bulk-orders.liquid", "body": {"type": "TEXT", "value": open(D+'/mk-bulk-orders.liquid').read()}},
             {"filename": "templates/page.m-to-be.json", "body": {"type": "TEXT", "value": open(D+'/page.m-to-be.json').read()}}]
    ex = gql('{ pages(first:5, query:"handle:m-to-be"){ nodes{ id handle } } }')["pages"]["nodes"]
    print("existing page:", ex)
    if not RUN: sys.exit("dry run")
    M = "mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }"
    print(gql(M, {"t": t, "f": files}))
    if not ex:
        print(gql('mutation($p:PageCreateInput!){ pageCreate(page:$p){ page{ id handle } userErrors{ field message } } }',
              {"p": {"title": "M to Be | Bulk Orders", "handle": "m-to-be", "templateSuffix": "m-to-be", "isPublished": True, "body": ""}}))
else:
    m = [x for x in gql('{ menus(first:20){ nodes{ id handle title items{ title url type resourceId items{ title url type resourceId } } } } }')["menus"]["nodes"] if x["handle"] == "main-menu"][0]
    assert not any(i["title"].startswith("M to Be") for i in m["items"])
    def conv(i): return {"title": i["title"], "url": i["url"], "type": i["type"], **({"resourceId": i["resourceId"]} if i["resourceId"] else {}), "items": [conv(c) for c in i.get("items") or []]}
    items = [conv(i) for i in m["items"]]
    k = [i["title"] for i in items].index("Accessories")
    pg = gql('{ pages(first:1, query:"handle:m-to-be"){ nodes{ id } } }')["pages"]["nodes"][0]["id"]
    items.insert(k+1, {"title": "M to Be Bulk Orders", "url": "/pages/m-to-be", "type": "PAGE", "resourceId": pg, "items": []})
    print([i["title"] for i in items])
    if not RUN: sys.exit("dry run")
    bk = '/home/user/mockers/theme/backup/2026-12-25-m-to-be'; os.makedirs(bk, exist_ok=True)
    json.dump(m, open(bk+'/main-menu.json', 'w'), indent=1)
    print(gql('mutation($id:ID!,$t:String!,$h:String!,$i:[MenuItemUpdateInput!]!){ menuUpdate(id:$id,title:$t,handle:$h,items:$i){ menu{ id } userErrors{ field message } } }',
              {"id": m["id"], "t": m["title"], "h": m["handle"], "i": items}))
