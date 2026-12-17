# Owner 17 Dec: SORRY PRINCESS is not sold on hoodies -> set the hoodie product to DRAFT (reversible: set ACTIVE again). Dry run unless --run.
import sys; sys.path.insert(0,'/home/user/mockers')
from shopify_upload_file import gql
p=gql('{productByHandle(handle:"sorry-princess-hoodie"){id title status totalInventory}}')['productByHandle']; print(p)
if '--run' in sys.argv:
    r=gql('mutation($i:ProductUpdateInput!){productUpdate(product:$i){product{id status} userErrors{message}}}',{'i':{'id':p['id'],'status':'DRAFT'}}); print(r)
