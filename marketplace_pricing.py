#!/usr/bin/env python3
"""Amazon.eg / noon Egypt prices (owner rule, 6 Dec 2026): marketplace price must cover ALL marketplace fees
and still leave us the Mockers site price + 5%.
  net = P - 1.14 * (r * P + F)   (fees are charged excl. 14% VAT, VAT added on top)
  P   = (1.05 * S + 1.14 * F) / (1 - 1.14 * r), rounded up to ...9
Fees read 6 Dec 2026 from sell.amazon.eg/pricing (Easy Ship, Apparel referral; table shows 12%, footnote says the
12% was an FBA promo 15 Dec 2025-30 Jun 2026, so 15% is used until Seller Central confirms) and
helpcenter.noon.partners 'FBP fees in Egypt' (Apparel 15%, Direct Ship pickup fee by weight, from 1 Feb 2026).
Packed weights are estimates: confirm by weighing one packed parcel of each type.
  python3 marketplace_pricing.py [referral_rate]"""
import math, sys
R = float(sys.argv[1]) if len(sys.argv) > 1 else 0.15
# type: (site price, packed kg est., Amazon Easy Ship fee, noon pickup fee)
T = {"Hoodie": (1599, 0.9, 53, 52.5), "Sweatshirt": (1499, 0.8, 53, 52.5),
     "Oversized Heavy Premium": (930, 0.35, 51, 50.5), "Oversized Light-Soft": (778, 0.3, 51, 50.5),
     "Regular Fit T-Shirt": (679, 0.3, 51, 50.5), "Thermal Flask": (550, 0.5, 51, 50.5),
     "Bucket Hat": (750, 0.2, 45.5, 45), "Duffle Bag": (968, 1.2, 57.5, 57)}
def price(S, F, r=R): return int(math.ceil(((1.05 * S + 1.14 * F) / (1 - 1.14 * r) + 1) / 10) * 10 - 1)
if __name__ == "__main__":
    print(f"referral {R:.0%}\n{'type':26}{'site':>6}{'amazon':>8}{'noon':>7}  net on amazon")
    for k, (S, kg, fa, fn) in T.items():
        a, n = price(S, fa), price(S, fn); net = a - 1.14 * (R * a + fa)
        print(f"{k:26}{S:>6}{a:>8}{n:>7}  {net:.0f} (site x{net / S:.3f})")
