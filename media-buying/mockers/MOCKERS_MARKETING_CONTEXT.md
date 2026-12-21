# Mockers marketing context: facts, assumptions, MISSING

Dated 21 Dec 2026. Short version for skills: `.claude/product-marketing.md`.
**V** = verified (source given) · **S** = supported finding · **H** = hypothesis · **A** = untested assumption · **C** = conflict · **M** = MISSING.

## Business
| # | Item | Class | Source |
|---|---|---|---|
| 1 | Egyptian print-on-demand apparel brand, sarcastic English slogans and pop-culture parodies; owner is the user's friend | V | CLAUDE.md, site |
| 2 | Shopify Basic, EGP, store `mockers-shop.myshopify.com`, 496 active products | V | Admin API 21 Dec |
| 3 | Live theme still named "Mockers catalogue rebuild (staging)" (updated 19 Dec) | V | Admin API |
| 4 | Sales channels: Online Store, POS, Facebook & Instagram, TikTok | V | Admin API publications |
| 5 | Prices EGP: hoodie 1,599 (compare-at 2,150), sweatshirt 1,499, heavy tee 930, light tee 778, regular tee 679, hat 750, duffle 968 | V | mobile PDP 21 Dec |
| 6 | Offers live: 4-for-3 hoodies/sweatshirts until 31 Dec; free tee on 2,990+; "free delivery & COD all over Egypt" | V | site banner/PDP |
| 7 | Customers paid EGP 80–95 shipping on all 17 orders 24 Oct–13 Nov; EGP 0 on all 30 orders from 29 Nov (list price EGP 80 discounted to FREE at checkout) | V | Shopify orders (total − subtotal); mobile checkout 21 Dec |
| 8 | Free shipping started between 14 and 29 Nov, together with the `dec26` campaign and the winter offers | V (timing) | 7 |
| 9 | PDP "returned or exchanged within 30 days" vs refund policy "exchange only, defects within 48 h" | C | site |
| 10 | Unit costs not stored in Shopify (0 of 77 line items) | V | Admin API |
| 11 | Product costs, courier fees, COD fees | M | owner |
| 12 | Brand voice guide | M | none in repo |

## Customers and demand (24 Oct–21 Dec, 47 non-cancelled orders)
| Item | Value | Class |
|---|---|---|
| Geography | Cairo 33, Giza 11, 5 other governorates 1 each | V |
| Payment | 70% COD, rest Paymob card | V |
| Returning-customer orders | 14 of 47 (30%) | V |
| Hoodies + sweatshirts share of line revenue | ~80% | V |
| Age, gender, interests | — | M |
| Core buyer 18–30 urban, Instagram-native | — | H |
| Humour/identity and gifting are the purchase motives | — | H |

## Marketing
| Item | Class | Source |
|---|---|---|
| Meta pixel script loads on product pages | V | mobile render, request to connect.facebook.net |
| CAPI, dedup, EMQ, domain verification | M | Events Manager |
| GA4/GTM | V (absent) | page source and render |
| Microsoft Clarity installed | V | render |
| Meta paid UTMs: numeric IDs Oct–Nov; manual `dec26` + `a2_bestvideo`/`b1_carousel` from 29 Nov | V | Shopify journeys |
| Spend, budget, campaign settings, results in Meta | M | Meta export |
| Ad disapprovals or account restrictions | M | Account Quality |
| Competitors | M | owner |
