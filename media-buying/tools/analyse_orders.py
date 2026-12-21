#!/usr/bin/env python3
"""
Aggregate the private read-only order extract into PII-free companion CSVs.

  python3 analyse_orders.py            # reads ../private/orders_readonly.json
                                       # writes ../data/*.csv and ../data/orders_summary.json

No order numbers, customer identifiers or addresses are written. Only counts and sums.
Attribution here is Shopify last-visit / first-visit UTM (customerJourneySummary),
NOT Meta-reported attribution. The two must be reported separately.
"""
import csv, json, os, collections as C, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "private", "orders_readonly.json")
OUT = os.path.join(HERE, "..", "data")

# Periods are defined by observed tagging regimes and the order gap, not by a plan.
PERIODS = [
    ("P1 auto-UTM era", "2026-10-24", "2026-11-13"),
    ("P2 zero-order gap", "2026-11-14", "2026-11-25"),
    ("P3 dec26 era", "2026-11-26", "2026-12-21"),
]


def money(x):
    return float(x["shopMoney"]["amount"]) if x and x.get("shopMoney") else 0.0


def visit(o, which):
    cj = o.get("customerJourneySummary") or {}
    v = cj.get(which) or {}
    u = v.get("utmParameters") or {}
    return v, u


def channel(o, which="lastVisit"):
    v, u = visit(o, which)
    src = (u.get("source") or "").lower()
    med = (u.get("medium") or "").lower()
    content = (u.get("content") or "").lower()
    vsrc = (v.get("source") or "").lower()
    if content == "link_in_bio":
        return "Instagram bio link (organic)"
    if src in ("facebook", "meta") and med in ("paid", "paid_social", "cpc"):
        return "Meta paid (UTM)"
    if src == "ig" and med == "social":
        return "Instagram organic (UTM ig/social)"
    if not v:
        return "No journey data"
    if vsrc == "direct":
        return "Direct / untracked"
    if "google" in vsrc:
        return "Google (organic/unknown)"
    if "facebook" in vsrc or "instagram" in vsrc:
        return "Meta untagged referral"
    return "Other referral"


def period_of(day):
    for name, a, b in PERIODS:
        if a <= day <= b:
            return name
    return "outside"


def status(o):
    if o.get("cancelledAt"):
        return "cancelled"
    if o["displayFulfillmentStatus"] == "FULFILLED":
        return "fulfilled"
    return "open"


def write(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)


def main():
    data = json.load(open(SRC))
    orders = [o for o in data["orders"] if not o.get("test")]
    os.makedirs(OUT, exist_ok=True)

    # ---- per-order derived records (kept in memory only)
    recs = []
    for o in orders:
        day = o["createdAt"][:10]
        _, lu = visit(o, "lastVisit")
        _, fu = visit(o, "firstVisit")
        cj = o.get("customerJourneySummary") or {}
        recs.append(dict(
            day=day, week=dt.date.fromisoformat(day).isocalendar()[1], period=period_of(day),
            status=status(o), fin=o["displayFinancialStatus"],
            total=money(o["currentTotalPriceSet"]), subtotal=money(o["currentSubtotalPriceSet"]),
            original_total=money(o["totalPriceSet"]), shipping_list=money(o["totalShippingPriceSet"]),
            shipping=max(0.0, money(o["currentTotalPriceSet"]) - money(o["currentSubtotalPriceSet"])),
            discounts=money(o["totalDiscountsSet"]), refunded=money(o["totalRefundedSet"]),
            outstanding=money(o["totalOutstandingSet"]),
            cod="Cash on Delivery" in " ".join(o["paymentGatewayNames"]),
            province=(o.get("shippingAddress") or {}).get("province") or "MISSING",
            last=channel(o, "lastVisit"), first=channel(o, "firstVisit"),
            l_campaign=lu.get("campaign"), l_content=lu.get("content"),
            f_campaign=fu.get("campaign"),
            order_index=cj.get("customerOrderIndex"), lifetime=o.get("customer_lifetime_orders"),
            lines=o["lineItems"]["nodes"],
            unit_costs=[(li.get("variant") or {}).get("inventoryItem", {}).get("unitCost") for li in o["lineItems"]["nodes"]],
        ))

    def agg(rows):
        live = [r for r in rows if r["status"] != "cancelled"]
        return dict(
            orders_placed=len(rows), orders_cancelled=sum(r["status"] == "cancelled" for r in rows),
            orders_not_cancelled=len(live), orders_fulfilled=sum(r["status"] == "fulfilled" for r in rows),
            orders_open=sum(r["status"] == "open" for r in rows),
            booked_revenue=round(sum(r["original_total"] for r in rows), 2),
            current_revenue_not_cancelled=round(sum(r["total"] for r in live), 2),
            fulfilled_revenue=round(sum(r["total"] for r in live if r["status"] == "fulfilled"), 2),
            shipping_paid_by_customers=round(sum(r["shipping"] for r in live), 2),
            shipping_list_price_before_discount=round(sum(r["shipping_list"] for r in live), 2),
            orders_free_shipping=sum(1 for r in live if r["shipping"] < 0.5),
            refunded=round(sum(r["refunded"] for r in rows), 2),
            marked_paid=sum(r["fin"] == "PAID" for r in live),
            outstanding_amount=round(sum(r["outstanding"] for r in live), 2),
            cod_share=round(sum(r["cod"] for r in live) / len(live), 3) if live else None,
            aov_not_cancelled=round(sum(r["total"] for r in live) / len(live), 2) if live else None,
            first_orders=sum(r["order_index"] == 1 for r in live),
            repeat_orders=sum((r["order_index"] or 0) > 1 for r in live),
        )

    summary = {"source": "Shopify Admin API (read-only), extracted " + data["extracted_at"],
               "window": [min(r["day"] for r in recs), max(r["day"] for r in recs)],
               "currency": "EGP", "attribution_basis": "Shopify customerJourneySummary UTM, last and first visit",
               "all": agg(recs), "periods": {}}
    for name, a, b in PERIODS:
        rows = [r for r in recs if r["period"] == name]
        days = (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days + 1
        s = agg(rows); s["days"] = days
        s["orders_per_day"] = round(s["orders_not_cancelled"] / days, 2)
        summary["periods"][name] = s

    # ---- channel x period (last visit) and first-touch
    cols = ["orders_not_cancelled", "current_revenue_not_cancelled", "orders_fulfilled", "first_orders", "repeat_orders"]
    out = []
    for basis in ("last", "first"):
        groups = C.defaultdict(list)
        for r in recs:
            groups[(basis, r["period"], r[basis])].append(r)
        for k in sorted(groups):
            a = agg(groups[k]); out.append(list(k) + [a[c] for c in cols])
    write("channel_by_period.csv", ["touch_basis", "period", "channel"] + cols, out)

    # ---- Meta paid UTM detail (campaign/ad ids or names as tagged)
    groups = C.defaultdict(list)
    for r in recs:
        if r["last"] == "Meta paid (UTM)":
            groups[(r["period"], r["l_campaign"] or "MISSING", r["l_content"] or "MISSING")].append(r)
    out = []
    for k in sorted(groups):
        a = agg(groups[k]); out.append(list(k) + [a["orders_placed"], a["orders_cancelled"], a["orders_fulfilled"], a["current_revenue_not_cancelled"], a["first_orders"]])
    write("meta_paid_utm_last_click.csv", ["period", "utm_campaign", "utm_content", "orders_placed", "cancelled", "fulfilled", "revenue_not_cancelled", "first_orders"], out)

    # ---- weekly
    groups = C.defaultdict(list)
    for r in recs:
        groups[r["week"]].append(r)
    out = []
    for wk in sorted(groups):
        a = agg(groups[wk]); rs = groups[wk]
        meta = sum(1 for r in rs if r["last"] == "Meta paid (UTM)" and r["status"] != "cancelled")
        out.append([wk, min(r["day"] for r in rs), a["orders_not_cancelled"], a["current_revenue_not_cancelled"], meta])
    write("orders_weekly.csv", ["iso_week", "first_order_day", "orders_not_cancelled", "revenue_not_cancelled", "meta_paid_last_click_orders"], out)

    # ---- product type and design (line-item level, revenue = discounted line total)
    pt, design = C.defaultdict(lambda: [0, 0.0, 0, set()]), C.defaultdict(lambda: [0, 0.0, 0, set(), set()])
    for i, r in enumerate(recs):
        if r["status"] == "cancelled":
            continue
        for li in r["lines"]:
            p = li.get("product") or {}
            t = p.get("productType") or "MISSING type"
            title = (p.get("title") or li["title"]).strip()
            d = title.upper()
            for suf in (" HOODIE", " SWEATSHIRT", " OVERSIZED LIGHT-SOFT T-SHIRT", " OVERSIZED LIGHT-SOFT", " OVERSIZED HEAVY PREMIUM T-SHIRT", " OVERSIZED HEAVY PREMIUM", " REGULAR FIT T-SHIRT", " T-SHIRT", " DUFFLE BAG"):
                if d.endswith(suf):
                    d = d[: -len(suf)]; break
            d = d.removesuffix(" OVERSIZED").strip()
            q, rev = li["quantity"], money(li["discountedTotalSet"])
            pt[t][0] += q; pt[t][1] += rev; pt[t][3].add(i)
            pt[t][2] += 1 if r["last"] == "Meta paid (UTM)" else 0
            design[d][0] += q; design[d][1] += rev; design[d][3].add(i); design[d][4].add(t)
            design[d][2] += 1 if r["last"] == "Meta paid (UTM)" else 0
    write("product_type_summary.csv", ["product_type", "units", "line_revenue", "orders_containing", "lines_from_meta_paid_last_click", "unit_cost_in_shopify"],
          sorted([[k, v[0], round(v[1], 2), len(v[3]), v[2], "MISSING"] for k, v in pt.items()], key=lambda x: -x[2]))
    write("design_summary.csv", ["design", "units", "line_revenue", "orders_containing", "lines_from_meta_paid_last_click", "product_types"],
          sorted([[k, v[0], round(v[1], 2), len(v[3]), v[2], "|".join(sorted(v[4]))] for k, v in design.items()], key=lambda x: (-x[1], -x[2])))

    # ---- geography / payment
    prov = C.Counter(r["province"] for r in recs if r["status"] != "cancelled")
    write("province_summary.csv", ["province", "orders_not_cancelled"], prov.most_common())

    # ---- data quality register
    live = [r for r in recs if r["status"] != "cancelled"]
    dq = [
        ["unit cost recorded on variants", sum(1 for r in recs for c in r["unit_costs"] if c), sum(len(r["unit_costs"]) for r in recs), "Product costs absent in Shopify: contribution cannot be computed"],
        ["fulfilled orders still marked payment PENDING", sum(1 for r in live if r["status"] == "fulfilled" and r["fin"] == "PENDING"), sum(1 for r in live if r["status"] == "fulfilled"), "COD collection/refusal not recorded in Shopify: delivered vs collected unknown"],
        ["orders with return recorded", 0, len(recs), "No returns recorded; cannot tell if none occurred or none are logged"],
        ["orders with journey data", sum(1 for r in recs if r["last"] != "No journey data"), len(recs), ""],
        ["Meta paid last-click orders using numeric campaign-ID UTMs", sum(1 for r in recs if r["last"] == "Meta paid (UTM)" and (r["l_campaign"] or "").isdigit()), sum(1 for r in recs if r["last"] == "Meta paid (UTM)"), "Two tagging conventions in use (auto IDs vs manual 'dec26'); join to Meta export needs both"],
        ["discount codes used", 0, len(recs), ""],
    ]
    write("data_quality_checks.csv", ["check", "count", "of", "implication"], dq)
    json.dump(summary, open(os.path.join(OUT, "orders_summary.json"), "w"), indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
