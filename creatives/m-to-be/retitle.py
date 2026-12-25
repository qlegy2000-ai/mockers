"""25 Dec (owner 'inside it will read MOCKERS TO BUSINESS'): page title -> 'MtoB | Bulk Orders'. --run applies."""
import sys; sys.path.insert(0,'/home/user/mockers')
from shopify_upload_file import gql
if '--run' not in sys.argv: sys.exit("dry run: Page 166432702633 title -> MtoB | Bulk Orders")
print(gql('mutation{ pageUpdate(id:"gid://shopify/Page/166432702633", page:{title:"MtoB | Bulk Orders"}){ page{ title handle } userErrors{ message } } }'))
