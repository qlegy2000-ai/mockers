# Root-cause analysis: why results have been unsatisfactory

Date 21 Dec 2026. Evidence base: Shopify read-only (24 Oct–21 Dec), live site checks, repo history. **No Meta data.** So no cause is declared on CPA or ROAS grounds.

## The symptom, stated precisely
- **Against the goal:** EGP 500k in 3 weeks was set on 26 Nov. 26 Nov–16 Dec delivered 23 orders / EGP 52,204 (10%).
- **Against the store's own history:** December is *better* than October–November (1.15 vs 0.81 orders/day, AOV 2,133 vs 1,699). So "ads are not working" is not supported as stated; "sales are far below the goal, and nobody can tell whether ad spend is profitable" is.

## Ranked causes
| ID | Branch | Statement | Class | Evidence | Counter-evidence | Confidence | Impact | Test / fix | Depends on |
|---|---|---|---|---|---|---|---|---|---|
| RC-01 | Decision process | The goal was set without a baseline or budget: 500k needs ~14 orders/day vs 0.7–1.2 actual | **Root cause (of "unacceptable")** | Orders data; GROWTH_PLAN already warned | Owner may have had budget/plans not visible here | High | High | Re-set targets from baseline + budget + break-even (recovery plan days 1–7) | MD-03, MD-05 |
| RC-02 | Measurement | Profitability is unknowable: no product costs in Shopify, COD collection not written back (30/43 fulfilled "pending"), no courier outcome data, Meta spend not shared | **Root cause (of not being able to manage ads)** | data_quality_checks.csv | — | High | High | Cost table + weekly courier counts + Meta export | MD-01, 03, 04 |
| RC-03 | Measurement | Meta tracking quality unverified; mixed UTM conventions; no GA4 | Supported finding | Pixel loads; CAPI/EMQ unknown; 3 UTM styles | Shopify UTMs exist on 100% of orders | Medium | Medium–High | Events Manager check; one UTM template | MD-02 |
| RC-04 | Offer / economics | **Corrected 21 Dec:** free shipping is real (EGP 80 list price discounted to FREE at checkout) and started between 14 and 29 Nov. It may explain part of the December lift, and it moves about EGP 80 per order of courier cost onto the business | Fact (timing) / hypothesis (effect) | Orders: customers paid shipping on 17/17 orders up to 13 Nov and 0/30 from 29 Nov; mobile checkout | Season, campaign and offers changed at the same time | High (fact) / Low (effect) | Medium | Include the absorbed courier fee in contribution; keep free shipping unless contribution says otherwise (EXP-01) | MD-03 |
| RC-05 | Site / trust | Contradictory return terms (PDP 30-day returns vs policy exchange-only, 48 h defects) | Observed fact; impact hypothesis | Page text | — | High (fact) | Low–Medium | Align PDP text to the actual policy | Owner decision |
| RC-06 | Campaign | Volume too low for Meta optimisation, worsened by multiple campaigns | Supported hypothesis | ~3 Meta last-click orders/week; A and B campaigns running | Meta may attribute more than Shopify UTMs show | Medium | High | Consolidate; optimise on Purchase only; compare with Meta-reported purchases | MD-01 |
| RC-07 | Creative / policy | Many best-selling designs are profanity, alcohol, drug, mental-health or film/TV-IP themed → disapprovals, limited delivery or account risk; the ads may be forced onto weaker designs | Hypothesis | Design list (product_performance_matrix.csv) | No disapproval evidence seen | Low | Potentially High | Account Quality screenshot; policy-safe test (EXP-04) | MD-07 |
| RC-08 | Unknown | 12-day zero-order gap 14–25 Nov hit **all** channels (organic too) | Unknown | Orders by day | — | — | Medium | Owner explains (ads off? site change? Instagram pause?) | MD-11 |
| RC-09 | Offer | Stacked offers (compare-at 2,150, 4-for-3, free tee 2,990+, "free delivery") may confuse or look inflated | Hypothesis | PDP | AOV rose | Low | Low–Medium | Simplify after 31 Dec offer ends; test one clear offer | — |
| RC-10 | Decision process | Earlier rules (2-day kill, CTR 0.8%) used generic thresholds and an undefined target CPA; no pre-registered tests or decision log | Supported | GROWTH_PLAN | No evidence they were used | Medium | Medium | Evidence rules in SOPs; decision register now exists | — |
| RC-11 | Operations | COD refusal/return losses unknown | Unknown | — | — | — | Possibly High | Courier counts | MD-04 |

## Not supported as causes (yet)
- Site speed: mobile LCP ≈ 1.0 s on the OLD PEOPLE hoodie page, load 2.5 s. Not a primary suspect.
- Weak product demand: 30% repeat orders and organic Instagram orders argue against it.
- "Meta doesn't work in Egypt" or "the AI's advice failed": no evidence either way without spend data.

## Bottom line
The two root causes with evidence are a goal set without a baseline (RC-01) and a measurement system that cannot show profit per order or per ad (RC-02). Everything about ad efficiency stays a hypothesis until the Meta export, costs and courier outcomes arrive.
