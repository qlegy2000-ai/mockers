import sys, os, json
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
t = gql("""{ themes(first:1, roles:[MAIN]){ nodes{ id name } } }""")["themes"]["nodes"][0]
print(t)
fs = gql("""query($t:ID!){ theme(id:$t){ files(first:250, filenames:["config/settings_data.json","sections/*group*.json","sections/header*.json","sections/announcement*"]){ nodes{ filename body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }""", {"t": t["id"]})["theme"]["files"]["nodes"]
for f in fs:
    c = f["body"]["content"] if f["body"] else ""
    i = c.find("tag @mockers")
    if i < 0: i = c.find("FREE TEE")
    print(f["filename"], len(c), i)
    if i >= 0: print(c[max(0,i-1500):i+600])
    open('/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/'+f["filename"].replace('/','_'),'w').write(c)
