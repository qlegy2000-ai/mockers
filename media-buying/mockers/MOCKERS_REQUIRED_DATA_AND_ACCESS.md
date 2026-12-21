# Required data and access (minimum set)

Editable list: [`../data/missing_data_register.csv`](../data/missing_data_register.csv). Never paste passwords or tokens into chat. Files with customer data go into `media-buying/private/` (git-ignored), never into the repo.

## P0: blocks the audit
| ID | What | Why | Who | Easiest route |
|---|---|---|---|---|
| MD-01 | Meta Ads Manager export, **ad level, by day**, last 6–12 months: amount spent, impressions, reach, frequency, link clicks, results + result indicator, purchases, purchase conversion value, campaign/ad set/ad **IDs and names**, attribution setting | Spend, CPA, platform ROAS, fatigue; join to Shopify orders | Owner | CSV into this session, or sign in to the Meta Ads connector (read-only use only) |
| MD-02 | Events Manager screenshots: Purchase / AddToCart / InitiateCheckout counts, Pixel + Conversions API status, deduplication, Event Match Quality, domain verification | Measurement integrity | Owner | Screenshots |
| MD-03 | Cost table: blank, print, packaging per garment; courier fee delivered and refused; COD fee; Paymob fee % | Contribution, break-even CPA | Owner | 10-row table, no customer data |
| MD-04 | Courier outcome counts per week: shipped, delivered, refused, returned, collected | Delivered CPA, COD loss | Owner / operations | Weekly totals are enough |

## P1
MD-05 monthly budget ceiling · MD-06 Shopify order export older than 60 days · MD-07 Meta Account Quality (disapprovals) · MD-11 what happened 14–25 Nov.

## P2
MD-08 competitor names · MD-09 Instagram insights · MD-10 Clarity summary.

## Access decisions for the owner
- **Meta:** the Meta Ads connector in claude.ai can read and write. The mandate forbids mutation-capable access without separate authorisation, so the safer route is a CSV export. If the owner prefers the connector, they should first confirm whether it can be limited to read-only (MISSING: not verifiable from here).
- **Shopify token:** narrow scopes to `read_orders`, `read_products`, `read_analytics` (it currently also covers customers and payments).
