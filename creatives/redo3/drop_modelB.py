"""Owner 12 Dec: never use curly model B; ONE image per colour, mix men/women.
For MF / DUCK / BOOOOOBS hoodie+sweatshirt: women (newC/) replace man A on hoodie Offwhite/Black/IronGrey + sweatshirt
Offwhite/DarkGreen/Beetroot (same gallery spot + variant links); every __B image deleted (copies in deleted_from_store/modelB/).
NUDISM: men only (owner rule) -> just delete B.  SHOP=... TOKEN=proxy-injected python3 drop_modelB.py [--run]"""
import sys,os,urllib.request; sys.path.insert(0,'/home/user/mockers')
from shopify_upload_file import gql
from replace_media_lib import replace
RUN='--run' in sys.argv; H=os.path.dirname(os.path.abspath(__file__)); BK=H+'/deleted_from_store/modelB/'
P={'middle-fingers-hoodie':1,'middle-fingers-sweatshirt':1,'i-choose-violance-hoodie':1,'i-choose-violance-sweatshirt':1,
   'booooobs-hoodie':1,'booooobs-sweatshirt':1,'nudism-hoodie':0,'nudism-sweatshirt':0}
for h,women in P.items():
    p=gql('query($h:String!){ productByHandle(handle:$h){ id title media(first:60){ nodes{ id ... on MediaImage{ image{ url } } } } } }',{'h':h})['productByHandle']
    med=[(m['id'],m['image']['url'].split('?')[0]) for m in p['media']['nodes']]
    import re; B=[(i,u) for i,u in med if re.search(r'__B[_.]',u.rsplit('/',1)[1])]
    reps=[]
    if women:
        for f in sorted(os.listdir(H+'/newC')):
            if not f.startswith(h+'__'): continue
            col=f.split('__')[1]; A=[(i,u) for i,u in med if u.rsplit('/',1)[1].startswith(f'{h}__{col}__A')]
            if len(A)!=1: print('  !! no unique A for',f,A); continue
            reps.append((A[0],H+'/newC/'+f))
    print(f'{h}: {len(med)} images | replace A->woman {[os.path.basename(f) for _,f in reps]} | delete B {[u.rsplit("/",1)[1].split("_")[2] if False else u.rsplit("/",1)[1][:50] for _,u in B]}')
    if not RUN: continue
    for (aid,au),f in reps:
        open(BK+au.rsplit('/',1)[1],'wb').write(urllib.request.urlopen(au).read())
        replace(p['id'],aid,f)
    for i,u in B: open(BK+u.rsplit('/',1)[1],'wb').write(urllib.request.urlopen(u).read())
    if B:
        r=gql('mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p,mediaIds:$m){ deletedMediaIds mediaUserErrors{ message } } }',{'p':p['id'],'m':[i for i,_ in B]})['productDeleteMedia']
        print('   deleted',len(r['deletedMediaIds']),r['mediaUserErrors'])
