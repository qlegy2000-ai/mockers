#!/usr/bin/env python3
"""
E-commerce profitability calculator (stdlib only, Decimal arithmetic).

Every result is either a Decimal or an explicit status string:
  UNDEFINED_ZERO_DENOMINATOR, MISSING_INPUT, NONPOSITIVE_MARGIN
Never returns a misleading 0 for an unknown value.

CLI:
  python3 profit_calc.py --spend 1000 --revenue 4000 --var-costs 2400 --booked 20 --delivered 15
  python3 profit_calc.py --json inputs.json
"""
from __future__ import annotations
import argparse, json, sys
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

UNDEF = "UNDEFINED_ZERO_DENOMINATOR"
MISSING = "MISSING_INPUT"
NONPOS = "NONPOSITIVE_MARGIN"


def D(x):
    if x is None or x == "":
        return None
    try:
        return Decimal(str(x))
    except InvalidOperation:
        raise ValueError(f"not a number: {x!r}")


def _div(a, b):
    if a is None or b is None:
        return MISSING
    if isinstance(a, str):
        return a
    if b == 0:
        return UNDEF
    return a / b


def r2(x, places="0.01"):
    return x.quantize(Decimal(places), rounding=ROUND_HALF_UP) if isinstance(x, Decimal) else x


def compute(spend=None, realised_revenue=None, var_costs=None, booked_orders=None,
            delivered_orders=None, platform_revenue=None, new_customers=None,
            total_net_revenue=None, total_spend=None):
    """All money in one currency (EGP unless stated), one cohort, one period.

    realised_revenue: attributable NET REALISED revenue (delivered & collected, after
      discounts/refunds/returns). platform_revenue: Meta-reported purchase value. They
      are kept separate and never substituted for each other.
    var_costs: COMPLETE non-advertising variable costs for the same orders (COGS, print,
      shipping/fulfilment, payment/COD fees, failed-delivery costs). None = unknown.
    """
    spend, rev, vc = D(spend), D(realised_revenue), D(var_costs)
    booked, deliv, prev = D(booked_orders), D(delivered_orders), D(platform_revenue)
    newc, tot_rev, tot_spend = D(new_customers), D(total_net_revenue), D(total_spend)
    out = {}
    out["platform_roas"] = _div(prev, spend)
    out["realised_roas"] = _div(rev, spend)
    out["booked_cpa"] = _div(spend, booked)
    out["delivered_cpa"] = _div(spend, deliv)
    out["delivery_rate"] = _div(deliv, booked)
    out["cac_new_customer"] = _div(spend, newc) if newc is not None else MISSING
    out["mer"] = _div(tot_rev, tot_spend) if tot_rev is not None else MISSING

    if rev is None or vc is None:
        for k in ("pre_ad_contribution", "pre_ad_margin", "break_even_roas",
                  "break_even_delivered_cpa", "post_ad_contribution"):
            out[k] = MISSING
    else:
        pre = rev - vc
        out["pre_ad_contribution"] = pre
        margin = _div(pre, rev)
        out["pre_ad_margin"] = margin
        if isinstance(margin, Decimal) and margin > 0:
            out["break_even_roas"] = 1 / margin
            out["break_even_delivered_cpa"] = _div(pre, deliv)
        elif isinstance(margin, Decimal):
            out["break_even_roas"] = NONPOS
            out["break_even_delivered_cpa"] = NONPOS
        else:
            out["break_even_roas"] = margin
            out["break_even_delivered_cpa"] = margin
        out["post_ad_contribution"] = pre - spend if spend is not None else MISSING
    return out


def fmt(res):
    f = {}
    for k, v in res.items():
        if isinstance(v, Decimal):
            if k in ("pre_ad_margin", "delivery_rate"):
                f[k] = f"{r2(v * 100, '0.1')}%"
            elif k.endswith("roas") or k == "mer":
                f[k] = f"{r2(v)}x"
            else:
                f[k] = str(r2(v))
        else:
            f[k] = v
    return f


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json")
    for a in ("spend", "revenue", "var-costs", "booked", "delivered", "platform-revenue",
              "new-customers", "total-net-revenue", "total-spend"):
        ap.add_argument("--" + a)
    a = ap.parse_args(argv)
    if a.json:
        kw = json.load(open(a.json))
    else:
        kw = dict(spend=a.spend, realised_revenue=a.revenue, var_costs=a.var_costs,
                  booked_orders=a.booked, delivered_orders=a.delivered,
                  platform_revenue=a.platform_revenue, new_customers=a.new_customers,
                  total_net_revenue=a.total_net_revenue, total_spend=a.total_spend)
    print(json.dumps(fmt(compute(**kw)), indent=1))


if __name__ == "__main__":
    main()
