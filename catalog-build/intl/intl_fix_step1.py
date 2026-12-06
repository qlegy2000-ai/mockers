"""Step 1 of international setup (owner OK 6 Dec):
- delete shipping profiles 'pak test' + 'Saudi Profile' (their variants go back to General profile: fixes ADHD/duffle no-rate bug)
- remove Pakistan zone from General profile; set Pakistan market to DRAFT (owner: we don't ship to Pakistan)
- duffle bags Egypt only: new profile 'Egypt only (duffle bags)' with copies of the General Egypt zones/rates
- Gulf + Europe price lists +25% -> +40%
Dry run by default; --run executes."""
import os, json, sys, time, urllib.request
RUN = "--run" in sys.argv
def gql(q, v=None):
    r = urllib.request.Request(f"https://{os.environ['SHOP']}/admin/api/2026-07/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"Content-Type": "application/json", "X-Shopify-Access-Token": os.environ["TOKEN"]})
    d = json.load(urllib.request.urlopen(r))
    if d.get("errors"): print("ERR", d["errors"])
    return d.get("data")
def step(msg, q=None, v=None, path=None):
    print(("RUN " if RUN else "DRY ") + msg)
    if RUN and q:
        d = gql(q, v); res = d
        for k in (path or []): res = res[k] if res else None
        errs = (res or {}).get("userErrors") if isinstance(res, dict) else None
        print("    ->", errs if errs else "ok")
        return d

profiles = gql('{deliveryProfiles(first:10){nodes{id name default profileLocationGroups{locationGroup{id locations(first:5){nodes{id}}} locationGroupZones(first:100){nodes{zone{id name countries{code{countryCode} provinces{code}}} methodDefinitions(first:5){nodes{name rateProvider{... on DeliveryRateDefinition{price{amount}}}}}}}}}}}')["deliveryProfiles"]["nodes"]
gen = next(p for p in profiles if p["default"])
lg = gen["profileLocationGroups"][0]
loc_ids = [l["id"] for l in lg["locationGroup"]["locations"]["nodes"]]
eg_zones = [z for z in lg["locationGroupZones"]["nodes"] if z["zone"]["countries"][0]["code"]["countryCode"] == "EG"]
pk_zones = [z["zone"]["id"] for z in lg["locationGroupZones"]["nodes"] if z["zone"]["countries"][0]["code"]["countryCode"] == "PK"]

# 1. delete side profiles
for p in profiles:
    if p["name"] in ("pak test", "Saudi Profile"):
        step(f"delete profile {p['name']} ({p['id']})", 'mutation($id:ID!){deliveryProfileRemove(id:$id){job{id} userErrors{message}}}', {"id": p["id"]}, ["deliveryProfileRemove"])
if RUN: time.sleep(10)
# 2. remove PK zone from General
step(f"remove Pakistan zone(s) {pk_zones} from General profile",
     'mutation($id:ID!,$p:DeliveryProfileInput!){deliveryProfileUpdate(id:$id,profile:$p){profile{id} userErrors{message}}}',
     {"id": gen["id"], "p": {"zonesToDelete": pk_zones}}, ["deliveryProfileUpdate"])
mk = gql('{markets(first:50){nodes{id name status}}}')["markets"]["nodes"]
pkm = next(m for m in mk if m["name"] == "Pakistan")
step(f"Pakistan market {pkm['id']} -> DRAFT", 'mutation($id:ID!,$i:MarketUpdateInput!){marketUpdate(id:$id,input:$i){market{status} userErrors{message}}}',
     {"id": pkm["id"], "i": {"status": "DRAFT"}}, ["marketUpdate"])
# 3. duffle Egypt-only profile
duffle = []
cur = None
while True:
    d = gql('query($c:String){productVariants(first:250,after:$c,query:"product_type:\'Duffle Bag\'"){pageInfo{hasNextPage endCursor} nodes{id}}}', {"c": cur})["productVariants"]
    duffle += [n["id"] for n in d["nodes"]]
    if not d["pageInfo"]["hasNextPage"]: break
    cur = d["pageInfo"]["endCursor"]
# also the A LOT TO CARRY duffle if typed differently
extra = gql('{products(first:20,query:"title:*Duffle*"){nodes{productType variants(first:50){nodes{id}}}}}')["products"]["nodes"]
for p in extra: duffle += [v["id"] for v in p["variants"]["nodes"]]
duffle = sorted(set(duffle))
zones = [{"name": z["zone"]["name"], "countries": [{"code": "EG", "provinces": [{"code": pr["code"]} for pr in z["zone"]["countries"][0]["provinces"]]}],
          "methodDefinitionsToCreate": [{"name": m["name"], "rateDefinition": {"price": {"amount": m["rateProvider"]["price"]["amount"], "currencyCode": "EGP"}}} for m in z["methodDefinitions"]["nodes"]]}
         for z in eg_zones]
step(f"create profile 'Egypt only (duffle bags)': {len(zones)} Egypt zones {[ (z['name'], z['methodDefinitionsToCreate'][0]['rateDefinition']['price']['amount']) for z in zones]}, {len(duffle)} duffle variants",
     'mutation($p:DeliveryProfileInput!){deliveryProfileCreate(profile:$p){profile{id} userErrors{message}}}',
     {"p": {"name": "Egypt only (duffle bags)", "variantsToAssociate": duffle,
            "locationGroupsToCreate": [{"locations": loc_ids, "zonesToCreate": zones}]}}, ["deliveryProfileCreate"])
# 4. price lists +40%
pls = gql('{priceLists(first:20){nodes{id name currency parent{adjustment{type value}}}}}')["priceLists"]["nodes"]
for pl in pls:
    if pl["name"] in ("Gulf", "Europe"):
        step(f"price list {pl['name']} {pl['parent']['adjustment']} -> +40%",
             'mutation($id:ID!,$i:PriceListUpdateInput!){priceListUpdate(id:$id,input:$i){priceList{parent{adjustment{value}}} userErrors{message}}}',
             {"id": pl["id"], "i": {"parent": {"adjustment": {"type": "PERCENTAGE_INCREASE", "value": 40}}}}, ["priceListUpdate"])
