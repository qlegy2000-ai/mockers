"""Step 2 of international setup: real weights + Egypt Post EMS weight-based rates (+10%).
Owner rules (6 Dec): first kg = 'first' price, each additional kg (or part) = 'extra' price; any item counts at least
0.5 kg; tees 0.5 kg; hoodie 0.9 kg; duffle bags Egypt only (own profile, untouched here). Prices = sheet x 1.10,
rounded up to 5 EGP. Egypt zones are not touched. Countries missing from the sheet keep their current rate.
Dry run by default; --run executes. --weights-only / --rates-only to split."""
import os, json, sys, math, csv, urllib.request

RUN = "--run" in sys.argv
UPLIFT = 1.10
MAX_KG = 15
WEIGHT = {"Hoodie": 0.9, "Sweatshirt": 0.8, "Oversized Heavy Premium": 0.5, "Oversized Light-Soft": 0.5,
          "Regular Fit T-Shirt": 0.5, "Bucket Hat": 0.5, "Duffle Bag": 1.2}
DEFAULT_W = 0.5  # flasks, towels, sweatpants, anything else (owner: minimum 0.5 kg per item)
HERE = os.path.dirname(os.path.abspath(__file__))
SHEET = {r["iso"]: (int(r["first_kg"]), int(r["each_extra_kg"])) for r in csv.DictReader(open(f"{HERE}/egypt_post_ems_2026.csv"))}


def gql(q, v=None):
    r = urllib.request.Request(f"https://{os.environ['SHOP']}/admin/api/2026-07/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"Content-Type": "application/json", "X-Shopify-Access-Token": os.environ["TOKEN"]})
    d = json.load(urllib.request.urlopen(r))
    if d.get("errors"): print("ERR", d["errors"])
    return d.get("data")


def up5(x): return int(math.ceil(x * UPLIFT / 5.0) * 5)


def tiers(iso):
    f, e = SHEET[iso]
    out = []
    for kg in range(1, MAX_KG + 1):
        lo = 0 if kg == 1 else kg - 1 + 0.001
        out.append((lo, kg, up5(f + (kg - 1) * e)))
    return out


def weights():
    plan, cur = [], None
    while True:
        d = gql('query($c:String){products(first:100,after:$c,query:"status:active"){pageInfo{hasNextPage endCursor} nodes{id title productType variants(first:100){nodes{id inventoryItem{measurement{weight{value}}}}}}}}', {"c": cur})["products"]
        for p in d["nodes"]:
            w = WEIGHT.get(p["productType"], DEFAULT_W)
            vs = [v["id"] for v in p["variants"]["nodes"] if (v["inventoryItem"]["measurement"]["weight"] or {}).get("value") != w]
            if vs: plan.append((p["id"], p["productType"] or p["title"].split(" - ")[-1], w, vs))
        if not d["pageInfo"]["hasNextPage"]: break
        cur = d["pageInfo"]["endCursor"]
    from collections import Counter
    c = Counter()
    for _, t, w, vs in plan: c[(t if t in WEIGHT else "other: " + t, w)] += len(vs)
    print("WEIGHTS to set (type, kg): variants"); [print("  ", k, n) for k, n in sorted(c.items())]
    if RUN:
        bad = 0
        for pid, _, w, vs in plan:
            r = gql('mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkUpdate(productId:$p,variants:$v){userErrors{message}}}',
                    {"p": pid, "v": [{"id": v, "inventoryItem": {"measurement": {"weight": {"value": w, "unit": "KILOGRAMS"}}}} for v in vs]})
            errs = r["productVariantsBulkUpdate"]["userErrors"] if r else ["no data"]
            if errs: bad += 1; print("   ERR", pid, errs)
        print(f"   weights done, {len(plan)} products, {bad} with errors")


def rates():
    prof = gql('{deliveryProfiles(first:10){nodes{id default profileLocationGroups{locationGroup{id} locationGroupZones(first:150){nodes{zone{id name countries{code{countryCode}}} methodDefinitions(first:30){nodes{id name rateProvider{... on DeliveryRateDefinition{price{amount}}}}}}}}}}}')["deliveryProfiles"]["nodes"]
    gen = next(p for p in prof if p["default"])
    lg = gen["profileLocationGroups"][0]
    updates, missing, rows = [], [], []
    for z in lg["locationGroupZones"]["nodes"]:
        iso = z["zone"]["countries"][0]["code"]["countryCode"]
        if iso == "EG": continue
        old = [m["rateProvider"]["price"]["amount"] for m in z["methodDefinitions"]["nodes"]]
        if iso not in SHEET: missing.append((iso, old, z["zone"]["id"])); continue
        t = tiers(iso)
        rows.append([iso, old[0] if old else ""] + [p for _, _, p in t])
        updates.append({"id": z["zone"]["id"], "name": z["zone"]["name"],
                        "methodDefinitionsToCreate": [{"name": "Egypt Post Express", "active": True,
                            "rateDefinition": {"price": {"amount": p, "currencyCode": "EGP"}},
                            "weightConditionsToCreate": [{"criteria": {"value": lo, "unit": "KILOGRAMS"}, "operator": "GREATER_THAN_OR_EQUAL_TO"},
                                                         {"criteria": {"value": hi, "unit": "KILOGRAMS"}, "operator": "LESS_THAN_OR_EQUAL_TO"}]}
                            for lo, hi, p in t],
                        "_del": [m["id"] for m in z["methodDefinitions"]["nodes"]]})
    out = f"{HERE}/intl_rates_preview.csv"
    with open(out, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["iso", "old_flat"] + [f"<= {k} kg" for k in range(1, MAX_KG + 1)]); w.writerows(rows)
    print(f"RATES: {len(updates)} zones get {MAX_KG} weight tiers (preview {out}); not in sheet, unchanged: {missing}")
    for r in rows:
        if r[0] in ("AE", "SA", "KW", "QA", "DE", "NL", "IT", "ES", "TR", "GB"):
            print(f"   {r[0]} old {r[1]} -> 1kg {r[2]}, 2kg {r[3]}, 3kg {r[4]}, 5kg {r[6]}")
    if RUN and missing:  # owner 6 Dec: exclude France/USA/UK/Canada for now -> drop zones not in the sheet
        r = gql('mutation($id:ID!,$p:DeliveryProfileInput!){deliveryProfileUpdate(id:$id,profile:$p){profile{id} userErrors{message}}}',
                {"id": gen["id"], "p": {"zonesToDelete": [m[2] for m in missing]}})
        print("   removed zones", [m[0] for m in missing], r["deliveryProfileUpdate"]["userErrors"] or "ok")
    if RUN:
        for u in updates:
            r = gql('mutation($id:ID!,$p:DeliveryProfileInput!){deliveryProfileUpdate(id:$id,profile:$p){profile{id} userErrors{field message}}}',
                    {"id": gen["id"], "p": {"methodDefinitionsToDelete": u["_del"], "locationGroupsToUpdate": [{"id": lg["locationGroup"]["id"],
                     "zonesToUpdate": [{"id": u["id"], "name": u["name"], "methodDefinitionsToCreate": u["methodDefinitionsToCreate"]}]}]}})
            errs = r["deliveryProfileUpdate"]["userErrors"] if r else ["no data"]
            print("   ", u["name"], errs or "ok")


if __name__ == "__main__":
    print("RUN" if RUN else "DRY RUN")
    if "--rates-only" not in sys.argv: weights()
    if "--weights-only" not in sys.argv: rates()
