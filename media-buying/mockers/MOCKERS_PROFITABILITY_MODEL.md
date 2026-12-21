# Profitability model

Engine: `.claude/skills/mockers-profitability-analyst/scripts/profit_calc.py` (exact Decimal). Tests: `media-buying/tests/test_profit_calc.py` (Test C fixture and edge cases, passing).

## Formulas
As in the mandate, section 7B; implemented one-to-one. Platform ROAS and realised ROAS are separate outputs. Unknown → `MISSING_INPUT`; zero denominator → `UNDEFINED_ZERO_DENOMINATOR`; margin ≤ 0 → `NONPOSITIVE_MARGIN`.

## Mockers baseline (24 Oct–21 Dec)
| Item | Value | Status |
|---|---|---|
| Revenue, non-cancelled | 92,873 | V (includes EGP 1,375 shipping paid by customers in P1; free since 29 Nov) |
| Fulfilled revenue | 84,869 | V |
| Delivered / collected revenue | — | MISSING |
| Variable costs | — | MISSING |
| Meta spend | — | MISSING |
| Pre-/post-ad contribution, break-even ROAS/CPA, MER | — | MISSING (blocked by the three rows above) |

## Scenario arithmetic (not a forecast, not Mockers data)
Pure maths for planning conversations, using P3 AOV 2,133 and an assumed 100% collection. Replace with real costs as soon as they exist.
| Variable cost share of revenue | Pre-ad margin | Break-even ROAS | Break-even CPA per delivered order |
|---:|---:|---:|---:|
| 40% | 60% | 1.67x | 1,280 |
| 50% | 50% | 2.00x | 1,067 |
| 60% | 40% | 2.50x | 853 |
| 70% | 30% | 3.33x | 640 |
If, say, 15% of COD orders are refused, the break-even CPA per *booked* order falls by roughly that share plus the failed-shipping cost.

## Inputs needed (one short table from the owner)
Per garment: blank, print, packaging. Per order: courier fee delivered, courier fee refused/returned, COD collection fee, Paymob fee %, exchange reshipping. Promotional cost: free tee (blank + print), 4-for-3 discount, and the courier fee absorbed under free shipping (list price EGP 80 per order).
