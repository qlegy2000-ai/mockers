import sys, json
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
IDS = [10326985375913,10326985310377,10312793653417,10312794243241,10369741324457,10369741389993,10312805613737,10312805941417,10391207936169,10391208460457,10392836800681,10392836866217,10379615010985,10379614945449,10384749297833,10312800174249,10312800501929]
Q = """query($id:ID!){ product(id:$id){ title handle media(first:30){ nodes{ id alt ... on MediaImage{ image{ url } } } } variants(first:5){ nodes{ title media(first:1){ nodes{ id } } } } } }"""
out = {}
for i in IDS:
    p = gql(Q, {"id": f"gid://shopify/Product/{i}"})["product"]
    m = p["media"]["nodes"]
    print(p["title"], len(m), "| first:", m[0]["image"]["url"].split('/')[-1].split('?')[0], "| 2nd:", m[1]["image"]["url"].split('/')[-1].split('?')[0] if len(m)>1 else None, "| v1:", p["variants"]["nodes"][0]["title"])
    out[i] = p
json.dump(out, open('/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/media17.json','w'))
