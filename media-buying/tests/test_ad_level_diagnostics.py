"""Validation Test D (synthetic campaign analysis). Run: python3 -m pytest media-buying/tests -q"""
import csv, os, sys

HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, "..", "..", ".claude", "skills", "mockers-media-buying-director", "scripts"))
from ad_level_diagnostics import analyse  # noqa: E402

ROWS = list(csv.DictReader(open(os.path.join(HERE, "fixtures", "synthetic_meta_ads_egp.csv"))))


def by_name(ads):
    return {a["ad"].split()[0]: a for a in ads}


def test_labels_and_flags():
    ads, recon, ctx = analyse(ROWS, target_cpa=400, min_p=5, shop_orders=25, delivery_rate=0.6, margin=0.35)
    a = by_name(ads)
    assert a["SYN-A"]["label"] == "STRONG"
    assert a["SYN-B"]["label"] == "WEAK"
    assert "FATIGUE_RISK" in a["SYN-C"]["flags"]
    assert a["SYN-D"]["label"] == "INSUFFICIENT_DATA"          # low volume: no verdict
    assert a["SYN-E"]["label"] == "NOT_COMPARABLE"             # link-click results are not purchases
    assert "NON_PURCHASE_RESULT" in a["SYN-E"]["flags"]
    # tracking conflict: 37 platform purchases vs 25 shop orders
    assert recon["platform_purchases"] == 37 and recon["conflict"] is True
    # SYN-A: platform 10x x 0.6 delivery = 6x, still above break-even 2.86x: no flag
    assert "HIGH_PLATFORM_ROAS_LOW_CONTRIBUTION" not in a["SYN-A"]["flags"]


def test_high_roas_low_contribution_flag():
    rows = [dict(ROWS[2])]
    rows[0]["Purchases conversion value"] = "13000"   # platform ROAS 3.25 > BE 2.86; x0.6 = 1.95 < BE
    ads, _, _ = analyse(rows, target_cpa=400, margin=0.35, delivery_rate=0.6)
    assert "HIGH_PLATFORM_ROAS_LOW_CONTRIBUTION" in ads[0]["flags"]


def test_no_target_no_verdict():
    ads, _, _ = analyse(ROWS)
    assert all(x["label"] in ("INSUFFICIENT_DATA", "NO_TARGET_SET", "NOT_COMPARABLE") for x in ads)
