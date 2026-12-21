# 30-day recovery programme

Day 1 = the day the owner supplies the P0 data (MD-01 to MD-04). Not calendar promises. **No increase in spend is proposed** until the gate after days 1–7 is passed. Everything live is the owner's decision.

| Stage | Work | Owner of the work | Gate to pass |
|---|---|---|---|
| **Days 1–7** | Load Meta ad-level export; run Claude Ads `diagnose` + ad-level diagnostics; reconcile Meta purchases vs Shopify UTM orders vs courier delivered; build cost table and compute break-even ROAS/CPA; ranked root causes updated; set baseline (orders/day, delivered CPA, MER) | Claude (analysis), owner (data) | Reconciliation within ±25% or the gap explained; break-even CPA known; missing-data register updated |
| **Days 8–14** | Owner decisions on site fixes (return text, one card option, theme name) and on keeping free shipping once its cost is known; creative briefs for EXP-02/03; consolidation proposal (one sales campaign, purchase objective, policy-safe designs); risk-limited test budget request sized from break-even CPA × 10 purchases per arm | Owner approves; media buyer executes | **Owner authorises any live test separately** |
| **Days 15–21** | Read approved tests only after their pre-set evidence rule; weekly reconciliation with delivered outcomes; diagnose weak ads (hook vs offer vs landing) | Claude + media buyer | Evidence rule met, else extend the test |
| **Days 22–30** | Compare to baseline; retain/revise/discard each hypothesis in the decision register; propose next allocation and which reviews to automate | Claude proposes, owner decides | Delivered-order CPA ≤ break-even for ≥7 days **and** tracking reconciled → then, and only then, a scaling proposal |

## What to change first (no spend needed)
1. Put the absorbed free-shipping cost (about EGP 80 per order) into the cost table, so break-even CPA is correct. Free shipping itself is working as advertised (corrected 21 Dec).
2. Align the product-page return text with the refund policy.
3. Remove the duplicate card gateway; rename the "(staging)" theme.
4. One UTM template for all Meta ads: `utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.id}}&utm_content={{ad.id}}&utm_term={{adset.id}}` (IDs survive renames; names come from the export).
5. Record COD outcomes weekly (delivered / refused / collected counts).

## Expected impact
Not estimated: there is no spend or cost baseline to estimate from. The measurable outcome of days 1–7 is that the business can see profit per delivered order for the first time.

## Measures
Leading: link CTR, cost per add-to-cart, checkout-to-order rate. Business: orders/day, delivered-order CPA, MER, post-ad contribution. Both reported every week.
