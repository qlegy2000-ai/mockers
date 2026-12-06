"""Rename international shipping methods with delivery times (owner 6 Dec):
Gulf (AE SA KW QA OM BH) 7-12 business days, other countries 10-15. Dry run unless --run; --only=AE limits."""
import os, json, sys, urllib.request
RUN = "--run" in sys.argv
ONLY = next((a.split("=")[1].split(",") for a in sys.argv if a.startswith("--only=")), None)
GULF = {"AE", "SA", "KW", "QA", "OM", "BH"}
def gql(q, v=None):
    r = urllib.request.Request(f"https://{os.environ['SHOP']}/admin/api/2026-07/graphql.json", data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"Content-Type": "application/json", "X-Shopify-Access-Token": os.environ["TOKEN"]})
    d = json.load(urllib.request.urlopen(r)); 
    if d.get("errors"): print("ERR", d["errors"])
    return d.get("data")
p = next(x for x in gql('{deliveryProfiles(first:5){nodes{id default profileLocationGroups{locationGroup{id} locationGroupZones(first:150){nodes{zone{id name countries{code{countryCode}}} methodDefinitions(first:30){nodes{id name}}}}}}}}')["deliveryProfiles"]["nodes"] if x["default"])
lg = p["profileLocationGroups"][0]
for z in lg["locationGroupZones"]["nodes"]:
    iso = z["zone"]["countries"][0]["code"]["countryCode"]
    if iso == "EG" or (ONLY and iso not in ONLY): continue
    name = "Egypt Post Express (%s business days)" % ("7-12" if iso in GULF else "10-15")
    ms = [m for m in z["methodDefinitions"]["nodes"] if m["name"] != name]
    if not ms: continue
    print(("RUN " if RUN else "DRY ") + f"{iso}: {len(ms)} methods -> {name}")
    if RUN:
        r = gql('mutation($id:ID!,$p:DeliveryProfileInput!){deliveryProfileUpdate(id:$id,profile:$p){profile{id} userErrors{message}}}',
                {"id": p["id"], "p": {"locationGroupsToUpdate": [{"id": lg["locationGroup"]["id"], "zonesToUpdate": [{"id": z["zone"]["id"], "methodDefinitionsToUpdate": [{"id": m["id"], "name": name} for m in ms]}]}]}})
        print("    ", r["deliveryProfileUpdate"]["userErrors"] or "ok")
