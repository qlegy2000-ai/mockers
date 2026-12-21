#!/usr/bin/env python3
"""
Ad-level Meta export diagnostics (complements Claude Ads, which rolls UI CSVs up to campaign).

  python3 ad_level_diagnostics.py <meta_ads_export.csv> [--target-cpa N] [--min-purchases 5]
        [--shop-orders N] [--delivery-rate 0.85] [--margin 0.35]

Reads a Meta Ads Manager ad-level CSV (UI column names). Read-only, offline.
Every label is a PROPOSAL, never an instruction to change a live account.

Classification per ad (needs purchase-optimised rows; link-click "Results" are excluded):
  INSUFFICIENT_DATA   purchases < min_purchases AND spend < 2 x target CPA (or no target)
  STRONG              CPA <= target and purchases >= min
  WEAK                CPA > 1.5 x target with spend >= 2 x target, or zero purchases after 2 x target
  WATCH               everything else
Flags: FATIGUE_RISK (frequency >= 3.5 prospecting / >= 6 retargeting),
       CLICK_NO_BUY (CTR above median but CVR below half median),
       NON_PURCHASE_RESULT (Results are not purchases),
       HIGH_PLATFORM_ROAS_LOW_CONTRIBUTION (platform ROAS above break-even, but realised
         ROAS after delivery rate falls below break-even).
"""
import argparse, csv, re, statistics, sys

PURCHASE = re.compile(r"purchase", re.I)


def num(v):
    if v in (None, "", "-"):
        return None
    try:
        return float(str(v).replace(",", ""))
    except ValueError:
        return None


def col(row, *names):
    for n in names:
        for k in row:
            if k.lower().startswith(n.lower()):
                return row[k]
    return None


def analyse(rows, target_cpa=None, min_p=5, shop_orders=None, delivery_rate=None, margin=None):
    ads = []
    for r in rows:
        a = dict(
            campaign=col(r, "Campaign name"), adset=col(r, "Ad set name"), ad=col(r, "Ad name"),
            spend=num(col(r, "Amount spent")) or 0.0, impr=num(col(r, "Impressions")),
            freq=num(col(r, "Frequency")), clicks=num(col(r, "Link clicks")),
            results=num(col(r, "Results")), indicator=col(r, "Result indicator") or "",
            value=num(col(r, "Purchases conversion value", "Purchase conversion value")),
        )
        a["is_purchase"] = bool(PURCHASE.search(a["indicator"]))
        a["purchases"] = a["results"] if a["is_purchase"] else None
        a["ctr"] = a["clicks"] / a["impr"] if a["impr"] and a["clicks"] is not None else None
        a["cvr"] = a["purchases"] / a["clicks"] if a["purchases"] is not None and a["clicks"] else None
        a["cpa"] = a["spend"] / a["purchases"] if a["purchases"] else None
        a["platform_roas"] = a["value"] / a["spend"] if a["value"] is not None and a["spend"] else None
        ads.append(a)

    ctrs = [a["ctr"] for a in ads if a["ctr"] is not None]
    cvrs = [a["cvr"] for a in ads if a["cvr"] is not None]
    med_ctr = statistics.median(ctrs) if ctrs else None
    med_cvr = statistics.median(cvrs) if cvrs else None
    be = 1 / margin if margin and margin > 0 else None

    for a in ads:
        flags = []
        if not a["is_purchase"]:
            flags.append("NON_PURCHASE_RESULT")
            a["label"] = "NOT_COMPARABLE"
        else:
            p = a["purchases"] or 0
            if target_cpa is None:
                a["label"] = "INSUFFICIENT_DATA" if p < min_p else "NO_TARGET_SET"
            elif p < min_p and a["spend"] < 2 * target_cpa:
                a["label"] = "INSUFFICIENT_DATA"
            elif p >= min_p and a["cpa"] is not None and a["cpa"] <= target_cpa:
                a["label"] = "STRONG"
            elif a["spend"] >= 2 * target_cpa and (p == 0 or (a["cpa"] and a["cpa"] > 1.5 * target_cpa)):
                a["label"] = "WEAK"
            else:
                a["label"] = "WATCH"
        retarget = bool(re.search(r"retarget|visitor|engag|cart", f'{a["campaign"]} {a["adset"]}', re.I))
        if a["freq"] is not None and a["freq"] >= (6 if retarget else 3.5):
            flags.append("FATIGUE_RISK")
        if med_ctr and med_cvr and a["ctr"] and a["cvr"] is not None and a["ctr"] > med_ctr and a["cvr"] < med_cvr / 2:
            flags.append("CLICK_NO_BUY")
        if be and delivery_rate and a["platform_roas"]:
            realised = a["platform_roas"] * delivery_rate
            a["realised_roas_est"] = realised
            if a["platform_roas"] >= be > realised:
                flags.append("HIGH_PLATFORM_ROAS_LOW_CONTRIBUTION")
        a["flags"] = flags

    recon = None
    plat = sum(a["purchases"] or 0 for a in ads if a["is_purchase"])
    if shop_orders is not None:
        recon = dict(platform_purchases=plat, shop_orders=shop_orders,
                     ratio=round(plat / shop_orders, 2) if shop_orders else "UNDEFINED_ZERO_DENOMINATOR",
                     conflict=bool(shop_orders and abs(plat - shop_orders) / shop_orders > 0.2))
    return ads, recon, dict(median_ctr=med_ctr, median_cvr=med_cvr, break_even_roas=be)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--target-cpa", type=float)
    ap.add_argument("--min-purchases", type=int, default=5)
    ap.add_argument("--shop-orders", type=int)
    ap.add_argument("--delivery-rate", type=float)
    ap.add_argument("--margin", type=float)
    a = ap.parse_args(argv)
    rows = list(csv.DictReader(open(a.csv, encoding="utf-8-sig")))
    ads, recon, ctx = analyse(rows, a.target_cpa, a.min_purchases, a.shop_orders, a.delivery_rate, a.margin)
    w = csv.writer(sys.stdout)
    w.writerow(["ad", "spend", "purchases", "cpa", "ctr_pct", "cvr_pct", "freq", "platform_roas", "label", "flags"])
    for x in ads:
        w.writerow([x["ad"], round(x["spend"], 2), x["purchases"], round(x["cpa"], 2) if x["cpa"] else None,
                    round(100 * x["ctr"], 2) if x["ctr"] else None, round(100 * x["cvr"], 2) if x["cvr"] is not None else None,
                    x["freq"], round(x["platform_roas"], 2) if x["platform_roas"] else None, x["label"], "|".join(x["flags"])])
    print("# context:", ctx)
    if recon:
        print("# reconciliation:", recon)
    print("# labels are proposals for human review; nothing is changed in any account")


if __name__ == "__main__":
    main()
