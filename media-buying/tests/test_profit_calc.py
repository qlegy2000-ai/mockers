"""Validation Test C (mandate section 12) plus edge cases. Run: python3 -m pytest media-buying/tests -q"""
import os, sys
from decimal import Decimal

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".claude", "skills",
                                "mockers-profitability-analyst", "scripts"))
from profit_calc import compute, fmt, UNDEF, MISSING, NONPOS  # noqa: E402


def test_fixture_c():
    r = compute(spend=1000, realised_revenue=4000, var_costs=2400, booked_orders=20, delivered_orders=15)
    f = fmt(r)
    assert f["realised_roas"] == "4.00x"
    assert f["booked_cpa"] == "50.00"
    assert f["delivered_cpa"] == "66.67"
    assert f["pre_ad_contribution"] == "1600.00"
    assert f["pre_ad_margin"] == "40.0%"
    assert f["break_even_roas"] == "2.50x"
    assert f["post_ad_contribution"] == "600.00"
    # no new-customer count -> CAC must not be computed
    assert r["cac_new_customer"] == MISSING
    # break-even delivered CPA = 1600 / 15
    assert f["break_even_delivered_cpa"] == "106.67"


def test_platform_and_realised_revenue_kept_separate():
    r = compute(spend=1000, realised_revenue=4000, var_costs=2400, platform_revenue=7000)
    assert r["platform_roas"] == Decimal(7)
    assert r["realised_roas"] == Decimal(4)


def test_missing_costs_no_false_profit():
    r = compute(spend=1000, realised_revenue=4000, var_costs=None, booked_orders=20)
    for k in ("pre_ad_contribution", "pre_ad_margin", "break_even_roas", "post_ad_contribution"):
        assert r[k] == MISSING
    assert r["booked_cpa"] == Decimal(50)


def test_zero_spend_and_zero_orders_undefined():
    r = compute(spend=0, realised_revenue=4000, var_costs=2400, booked_orders=0, delivered_orders=0)
    assert r["realised_roas"] == UNDEF
    assert r["booked_cpa"] == UNDEF
    assert r["delivered_cpa"] == UNDEF
    assert r["break_even_delivered_cpa"] == UNDEF


def test_nonpositive_margin():
    r = compute(spend=500, realised_revenue=2000, var_costs=2000, delivered_orders=10)
    assert r["pre_ad_contribution"] == 0
    assert r["break_even_roas"] == NONPOS
    r = compute(spend=500, realised_revenue=2000, var_costs=2600, delivered_orders=10)
    assert r["break_even_roas"] == NONPOS
    assert r["post_ad_contribution"] == Decimal(-1100)


def test_zero_revenue():
    r = compute(spend=500, realised_revenue=0, var_costs=0)
    assert r["pre_ad_margin"] == UNDEF
    assert r["break_even_roas"] == UNDEF


def test_refund_reduces_realised_revenue_high_roas_low_contribution():
    # platform says 6x, but after refunds/returns realised revenue is 2,600 with 60% cost ratio
    r = compute(spend=1000, realised_revenue=2600, var_costs=1560, platform_revenue=6000)
    assert r["platform_roas"] == Decimal(6)
    assert r["post_ad_contribution"] == Decimal(2600 - 1560 - 1000)
    assert fmt(r)["break_even_roas"] == "2.50x"
