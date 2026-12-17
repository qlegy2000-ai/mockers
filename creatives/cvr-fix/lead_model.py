"""17 Dec (owner OK): on the 17 approved-image winter products, put a model photo of an in-stock colour first
(hoodie = Aegean Blue, sweatshirt = Dark Green), the cover second, and make that colour the first Color option value
so product pages open on it (not Black / XS). Dry run by default; --run applies. Backup: backup_17dec.json (original order)."""
import sys, json, re
sys.path.insert(0, '/home/user/mockers')
from shopify_upload_file import gql
RUN = '--run' in sys.argv
d = json.load(open('/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/media17.json'))
LEAD = {'Hoodie': ('Aegean Blue', ['AegeanBlue', 'Aegean']), 'Sweatshirt': ('Dark Green', ['DarkGreen'])}
backup = {}
for pid, p in d.items():
    g = 'Hoodie' if 'Hoodie' in p['title'] else 'Sweatshirt'
    colour, keys = LEAD[g]
    m = p['media']['nodes']
    names = [x['image']['url'].split('/')[-1].split('?')[0] for x in m]
    idx = next(i for i, n in enumerate(names) if any(k in n for k in keys))
    moves = [{"id": m[idx]['id'], "newPosition": "0"}, {"id": m[0]['id'], "newPosition": "1"}]
    opt = gql("""query($id:ID!){ product(id:$id){ options{ id name position optionValues{ id name } } } }""", {"id": f"gid://shopify/Product/{pid}"})["product"]["options"]
    col = next(o for o in opt if o['name'] == 'Color'); size = next(o for o in opt if o['name'] == 'Size')
    vals = [v['name'] for v in col['optionValues']]
    newvals = [colour] + [v for v in vals if v not in (colour, 'Black')] + (['Black'] if 'Black' in vals else [])
    backup[pid] = {"media": [x['id'] for x in m], "colors": vals}
    print(p['title'], '| first ->', names[idx], '| colours', vals, '->', newvals)
    if not RUN: continue
    r = gql("""mutation($id:ID!,$m:[MoveInput!]!){ productReorderMedia(id:$id, moves:$m){ job{ id } mediaUserErrors{ field message } } }""", {"id": f"gid://shopify/Product/{pid}", "m": moves})
    print('  media', r['productReorderMedia']['mediaUserErrors'] or 'ok')
    r = gql("""mutation($id:ID!,$o:[OptionReorderInput!]!){ productOptionsReorder(productId:$id, options:$o){ userErrors{ field message } } }""",
            {"id": f"gid://shopify/Product/{pid}", "o": [{"id": col['id'], "values": [{"name": v} for v in newvals]}, {"id": size['id']}]})
    print('  options', r['productOptionsReorder']['userErrors'] or 'ok')
if RUN: json.dump(backup, open('backup_17dec.json', 'w'), indent=1)
