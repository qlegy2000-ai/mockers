# Existing knowledge audit

Date 21 Dec 2026. Reviewer: Claude (Claude Code cloud session). Register data: [`../data/decision_register.csv`](../data/decision_register.csv).

## What was reviewed
| Source | Accessible? | Notes |
|---|---|---|
| Repo `qlegy2000-ai/mockers`: CLAUDE.md, GROWTH_PLAN.md (26 Nov), MOCKERS_CATALOGUE_PLAYBOOK.md, MIGRATION_PLAN_LIVE.md, PRODUCT_IMAGES_WORKFLOW.md, reports/, catalogue scripts | Yes | Preserved unchanged |
| claude.ai Project "Mockers" (project knowledge, saved instructions, chats, prior Meta Ads work) | **No** | This Claude Code session cannot read claude.ai Projects or their conversations. Anything there is **not** audited here |
| Meta Ads account, Events Manager | No | Connector needs owner sign-in; no export shared |
| Shopify live store | Yes, read-only | Orders limited to 60 days by API |

**Consequence:** the "prior Meta Ads work" the mandate refers to is visible here only through GROWTH_PLAN.md and the UTM footprints in Shopify orders. If the Project holds other recommendations (audiences, budgets, creatives), export them as a Markdown file into this repo so they can be added to the register.

## Prior recommendations: retain, revise or discontinue
Prior author: Claude (earlier session), GROWTH_PLAN.md, 26 Nov 2026. Assessed without defending it.

| ID | Recommendation | Implementation evidence | Outcome evidence | Verdict | What should have been different |
|---|---|---|---|---|---|
| 01 | EGP 500k in 3 weeks needs 150–250k spend; realistic 120–200k | Target appears unchanged | 23 orders / EGP 52,204 in 26 Nov–16 Dec (10% of target) | **Retain** the honesty | The 120–200k "realistic" range was itself unsupported (no spend or CPA data); should have been stated as unknown until Meta data arrived |
| 02 | Hide non-stock items; track inventory | Towel/sweatpants types gone; variants still untracked | 2 cancellations, none known stock-related | Retain, low priority | — |
| 03 | Hats as add-ons only | PDP "Complete the look" block | 0 hats sold | Retain | — |
| 04 | Verify Purchase event, CAPI dedup, EMQ before scaling | Pixel loads; rest unknown | Unknown | **Retain as P0** | Should have been a hard gate before any spend advice |
| 05 | Rename to Oversized HOODIE/SWEATSHIRT | Done (titles "… Oversized Hoodie") | n/a | Retain | — |
| 06 | One card option at checkout | Not done: both Paymob gateways used after 26 Nov | — | Retain | — |
| 07 | Rename "(staging)" theme | Not done | — | Retain | — |
| 08 | Bundle −10%, free shipping over 2,000, flask add-on | Owner chose 4-for-3, free tee 2,990+, "free delivery" | AOV 1,699 → 2,133 (+26%), confounded by winter mix | **Revise** | Free shipping (no minimum) was chosen instead of a 2,000 threshold; its cost per order must enter the profit model |
| 09 | 3 campaigns A/B/C (60/20/20) | UTMs suggest A (`a2_bestvideo`) and B (`b1_carousel`); no C | Meta last-click orders 12 in 26 days | **Revise** | At ~3 Meta orders/week, three campaigns starve learning; one sales campaign plus at most one retargeting set |
| 10 | Kill after 2 days at CPA > 1.5× target, CTR < 0.8%, freq > 3.5; scale +20%/day | No evidence of use | — | **Revise** | Target CPA was never computable (costs missing); 2-day and generic CTR thresholds are premature at this volume |
| 11 | COD refusal "often 10–25%" | — | Not measurable (30 of 43 fulfilled orders still "pending" payment in Shopify) | Revise: label as assumption | Should have been labelled A, not used in maths |

## Conflicts and gaps
- Return policy contradiction (C). (A free-shipping conflict reported on 21 Dec was wrong and is withdrawn: checkout discounts the EGP 80 to free.)
- CLAUDE.md "26 Nov: no orders since 13 Nov" vs current data: orders resumed 26 Nov (now updated).
- No record anywhere of Meta spend, so "results not acceptable" cannot yet be measured as cost efficiency; it can be measured against the sales target (10% achieved).
