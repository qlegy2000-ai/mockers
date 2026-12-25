"""25 Dec (owner 'link name is MtoB Bulk orders; later M2B Bulk orders'): rename the main-menu item. Dry run by default; --run applies."""
import sys, json
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
RUN = '--run' in sys.argv
NEW = "M2B Bulk orders"
m = gql('{ menus(first:10, query:"handle:main-menu"){ nodes{ id handle title items{ id title url type resourceId tags items{ id title url type resourceId tags items{ id title url type resourceId tags } } } } } }')["menus"]["nodes"]
m = [x for x in m if x["handle"] == "main-menu"][0]
def clean(it):
    d = {k: it[k] for k in ("id", "title", "url", "type", "tags") if it.get(k) is not None}
    if it.get("resourceId"): d["resourceId"] = it["resourceId"]
    d["items"] = [clean(c) for c in it.get("items", [])]
    return d
items = [clean(i) for i in m["items"]]
hit = [i for i in items if i["url"] == "/pages/m-to-be"]
assert len(hit) == 1, hit
print(hit[0]["title"], "->", NEW)
if not RUN: sys.exit("dry run")
hit[0]["title"] = NEW
r = gql('mutation($id:ID!,$t:String!,$h:String!,$i:[MenuItemUpdateInput!]!){ menuUpdate(id:$id,title:$t,handle:$h,items:$i){ menu{ items{ title } } userErrors{ message } } }',
        {"id": m["id"], "t": m["title"], "h": m["handle"], "i": items})
print(r)
