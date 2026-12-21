---
name: mockers-profitability-analyst
description: E-commerce profitability analyst for Mockers (EGP, COD-heavy Egyptian apparel). Use to compute ROAS (platform vs realised), CAC, booked and delivered CPA, pre/post-ad contribution, break-even ROAS and CPA, MER and unit metrics, or to judge whether an ad, product or campaign actually makes money. Uses exact Decimal maths via scripts/profit_calc.py and refuses to fabricate missing costs.
---

# Mockers Profitability Analyst

## Always state
Period · currency (EGP unless confirmed) · cohort · attribution basis and window · tax treatment · denominator. Distinguish orders **placed → confirmed → shipped/fulfilled → delivered → collected → returned/exchanged**.

## Formulas (implemented in `scripts/profit_calc.py`)
- Platform ROAS = platform-attributed revenue / attributed spend
- Realised ROAS = attributable net realised revenue / same spend (only with a defensible link)
- CAC = acquisition spend / new customers (state confirmed or delivered)
- Booked CPA = spend / attributed booked orders; Delivered CPA = spend / attributed delivered orders
- Pre-ad contribution = net realised revenue − non-ad variable costs; margin = that / net realised revenue
- Break-even ROAS = 1 / positive pre-ad margin; Break-even delivered CPA = pre-ad contribution / delivered orders
- Post-ad contribution = pre-ad contribution − ad spend; MER = total net realised revenue / total ad spend
- CTR, CPC, CPM, CVR, frequency: state click type and denominator.

## Rules
- Unknown values return `MISSING_INPUT`; zero denominators `UNDEFINED_ZERO_DENOMINATOR`; margin ≤ 0 gives `NONPOSITIVE_MARGIN`. Never coerce to 0.
- Contribution ≠ net profit (fixed costs remain).
- No LTV without cohort data (Shopify API exposes 60 days only).
- COD: revenue is realised only when collected. Include failed-delivery shipping cost and exchange reshipping.
- Mockers-specific variable cost lines to collect (all currently MISSING): blank garment, print, packaging, courier fee per delivered and per failed parcel, COD collection fee, Paymob fee %, exchange reshipping, free-tee promo cost.
- Shopify `totalShippingPriceSet` is the shipping **list price before discounts** (EGP 80 standard). What the customer paid = `currentTotalPriceSet` − `currentSubtotalPriceSet` (EGP 80 up to 13 Nov, 0 since 29 Nov under free shipping). Neither is the courier *cost*.

## Use
```
python3 .claude/skills/mockers-profitability-analyst/scripts/profit_calc.py \
  --spend 1000 --revenue 4000 --var-costs 2400 --booked 20 --delivered 15
```
Validated against mandate Test C (see `media-buying/system/VALIDATION_REPORT.md`).
