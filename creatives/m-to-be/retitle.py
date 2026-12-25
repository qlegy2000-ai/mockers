"""25 Dec (owner 'inside it will read MOCKERS TO BUSINESS'): page title -> 'M2B | Bulk Orders'. --run applies."""
import sys; sys.path.insert(0,'/home/user/mockers')
from shopify_upload_file import gql
if '--run' not in sys.argv: sys.exit("dry run: Page 166432702633 title -> M2B | Bulk Orders")
print(gql('mutation{ pageUpdate(id:"gid://shopify/Page/166432702633", page:{title:"M2B | Bulk Orders"}){ page{ title handle } userErrors{ message } } }'))
