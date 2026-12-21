# Daily media-buying SOP (15 minutes, read-only)

Run by: whoever operates the ads, with Claude (`/mockers-media-buying-director daily`). Output: proposals only.

## 1. Refresh (5 min)
```bash
SHOP=mockers-shop.myshopify.com TOKEN=proxy-injected python3 media-buying/tools/shopify_readonly_extract.py
python3 media-buying/tools/analyse_orders.py
```
Meta: export yesterday + last 7 days at ad level (columns in `data/missing_data_register.csv` MD-01) into `media-buying/private/meta/`, or read through an approved read-only connector.

## 2. Checks (in this order)
| Check | Rule | If it fails |
|---|---|---|
| Data freshness | Shopify and Meta both include yesterday | Stop: no decisions on stale data |
| Tracking | Meta purchases vs Shopify orders tagged Meta (last 7 days), ratio 0.8–1.25 | Flag `TRACKING_GAP`; no scale/cut proposals |
| Pacing | Spend vs approved daily budget ±20% | Investigate delivery, not performance |
| Orders | 0 orders for 2+ days while spend is on | Test the checkout on mobile; check stock and site |
| Ad-level | `ad_level_diagnostics.py` labels | Only WEAK with ≥2× target CPA spent may be proposed for pause |
| Fatigue | Frequency ≥3.5 (prospecting, 7 days) and CTR falling 3 days | Propose creative refresh, not budget change |
| Cancellations | Any cancelled order | Note reason; recount delivered CPA |

## 3. Never
- Judge the last 3 days as final (attribution lag) or act on one day.
- Use generic benchmarks (e.g. "CTR under 0.8%") as a kill rule. Use Mockers' own baseline once it exists.
- Change anything live. Write the proposal; the owner decides.

## 4. Output (paste into the action queue)
`date · data window · spend · orders (Meta UTM / all) · issues · proposals (13-field format) · approvals needed`.
