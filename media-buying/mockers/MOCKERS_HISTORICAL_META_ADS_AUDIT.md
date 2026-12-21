# Historical Meta Ads audit

Status: **PARTIAL.** Meta-side data (spend, impressions, reach, Meta-reported purchases, settings) is MISSING. What follows is the Shopify-side footprint of Meta ads, read-only, 24 Oct–21 Dec 2026 (all the API exposes).
Companion data: [`channel_by_period.csv`](../data/channel_by_period.csv), [`meta_paid_utm_last_click.csv`](../data/meta_paid_utm_last_click.csv), [`orders_weekly.csv`](../data/orders_weekly.csv), [`orders_summary.json`](../data/orders_summary.json), [`data_quality_checks.csv`](../data/data_quality_checks.csv).

## Definitions
- **Meta paid (UTM)**: Shopify `customerJourneySummary` visit with `utm_source` facebook/meta and `utm_medium` paid/paid_social. Not Meta's own attribution; no view-through; cross-device visits lost.
- **Instagram bio link (organic)**: `utm_content=link_in_bio`.
- Revenue = `currentTotalPriceSet` (after edits; includes the EGP 80 shipping customers paid in P1; shipping was free in P3), cancelled orders excluded. EGP.
- Periods are set by what the data shows, not by a plan: **P1** 24 Oct–13 Nov (Meta dynamic ID UTMs) · **P2** 14–25 Nov (no orders at all) · **P3** 26 Nov–21 Dec (`dec26` manual UTMs).

## Store-level results
| | P1 (21 d) | P2 (12 d) | P3 (26 d) |
|---|---:|---:|---:|
| Orders not cancelled | 17 | 0 | 30 |
| Orders/day | 0.81 | 0 | 1.15 |
| Revenue | 28,888 | 0 | 63,985 |
| AOV | 1,699 | — | 2,133 |
| First-time-buyer orders | 12 | 0 | 21 |
| COD share | 76% | — | 67% |
| Fulfilled / still open | 17 / 0 | — | 26 / 4 |
| Marked paid in Shopify | 4 | — | 10 |

## Meta footprint (last-visit basis)
| Period | Meta-paid orders | Revenue | First orders among them | Share of period orders |
|---|---:|---:|---:|---:|
| P1 | 7 | 12,825 | 4 | 41% |
| P3 | 12 | 22,936 | 11 | 40% |
First-visit basis (Meta started the journey): P1 10 orders / 19,161; P3 17 / 35,585.

| Campaign (UTM) | Ad (UTM) | Orders | Cancelled | Revenue |
|---|---|---:|---:|---:|
| 120248993306600701 | 120248993306620701 | 2 | 0 | 3,315 |
| 120249033743290701 | 120249034420620701 | 5 | 1 | 7,831 |
| 120249231707590701 | 120249231708830701 | 1 | 0 | 1,679 |
| 120247968246410701 | 120247983114240701 | 1 | 0 | 1,556 |
| dec26 | a2_bestvideo | 9 | 0 | 18,382 |
| dec26 | b1_carousel | 2 | 0 | 2,998 |
`a2_bestvideo` sends traffic to `/collections/winter-collection`; `b1_carousel` to the OLD PEOPLE hoodie page.

## What can be concluded
- **S** Meta ads produce about 40% of last-click orders and mainly **new** customers (11 of 12 in P3). Instagram bio-link organic traffic is equally large (10 orders, 21,023 in P3).
- **S** P3 is better than P1 on orders/day (+42%) and AOV (+26%). This is not proof the new campaign worked: season, offers, spend **and free shipping** (EGP 80 paid per order in P1, free in P3) all changed at the same time.
- **V** Two UTM conventions; joining Shopify orders to Meta ads needs both IDs and names in the Meta export.
- **Cannot conclude:** CPA, ROAS, profitability, frequency, fatigue, audience or placement effects, learning status, delivery problems. All need the Meta export (MD-01) and Events Manager (MD-02).

## Data integrity notes
- 30 of 43 fulfilled orders show payment PENDING: COD collections are not recorded back into Shopify, so "delivered" and "collected" are unknown.
- No returns recorded (0 of 49): either none or not logged.
- Claude Ads `diagnose` is ready to run on the export: `claude-ads-core diagnose <export.csv> --platform meta --currency EGP --business-revenue <Shopify net> --gross-margin <margin>`.
