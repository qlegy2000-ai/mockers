# Performance dashboard template

**Not live.** A template filled by the weekly SOP. Values below are the 21 Dec 2026 baseline where known; everything else is MISSING.
Companion data: `media-buying/data/orders_summary.json`, `orders_weekly.csv`, `channel_by_period.csv`.

## Header
Date range · sources and extraction time · currency EGP · attribution basis (Meta: account setting, MISSING; Shopify: last-visit UTM).

## Metrics
| Metric | Definition | Source | Baseline: P3 26 Nov–21 Dec (26 days) |
|---|---|---|---|
| Orders placed / not cancelled | Shopify orders, test excluded | Shopify | 31 / 30 |
| Orders per day | not cancelled / days | Shopify | 1.15 (P1: 0.81) |
| Revenue (booked, current not cancelled) | `totalPriceSet`, `currentTotalPriceSet` (includes shipping customers paid; 0 since 29 Nov) | Shopify | 65,564 / 63,985 |
| Fulfilled orders and revenue | `displayFulfillmentStatus = FULFILLED` | Shopify | 26 / 55,981 |
| Delivered, collected, refused | courier status | Courier | **MISSING** |
| Net realised revenue | collected − refunds − exchanges cost | Courier + Shopify | **MISSING** |
| Meta spend | amount spent | Meta | **MISSING** |
| Platform ROAS | Meta purchase value / spend | Meta | **MISSING** |
| Shopify-UTM Meta orders (last click) | orders with Meta paid UTM | Shopify | 12 orders, 22,936 |
| Booked CPA (Meta) | spend / Meta-UTM orders | Meta + Shopify | **MISSING** (spend) |
| Delivered-order CPA | spend / delivered Meta orders | all | **MISSING** |
| Pre-/post-ad contribution | see profitability model | costs | **MISSING** (costs) |
| Break-even ROAS / CPA | 1 / margin; contribution / delivered orders | costs | **MISSING** |
| MER | net realised revenue / total ad spend | all | **MISSING** |
| AOV | revenue not cancelled / orders | Shopify | 2,133 (P1: 1,699) |
| COD share | COD orders / orders | Shopify | 66.7% |
| Repeat share | customerOrderIndex > 1 | Shopify | 30% |
| Cancellations | cancelled / placed | Shopify | 1 of 31 |
| Tracking gap | Meta purchases / Shopify Meta orders | both | **MISSING** |
| Creative tests running | backlog items APPROVED and live | backlog | 0 approved |

## Layout
1. Freshness and tracking status bar (red if either fails) · 2. Money row: net realised revenue, spend, MER, post-ad contribution · 3. Acquisition row: Meta orders, booked and delivered CPA vs break-even · 4. Weekly trend (orders, revenue, Meta share) · 5. Creative table (labels, flags) · 6. Product table · 7. Issues and approval queue.

## Refresh
Weekly SOP. Build target: Google Sheets connector is available in this account and could host it (not created: needs owner approval because it would hold business data in a Google file).
