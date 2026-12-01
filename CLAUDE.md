# Mockers: project memory

Egyptian sarcastic-slogan apparel brand. Shopify store + catalogue scripts + growth plan.

## Stores
- **Live:** `mockers-shop.myshopify.com` / mockers.shop. Currency EGP, Basic plan, ~520 products (401 active).
- **Dev (old):** `mockersnew.myshopify.com`, not on the network allowlist.
- Live theme is named "Mockers catalogue rebuild (staging)".

## API access (cloud sessions, **"mockers" environment**)
- Start sessions in the **mockers** cloud environment (Default has no store access). Allowed hosts: mockers-shop.myshopify.com, mockers.shop, www.mockers.shop, cdn.shopify.com, checkout.pci.shopifyinc.com.
- Admin API token (NON-EXPIRING offline token from the OAuth approval-link flow, 26 Nov 2026; app client id 9a6f64b8…) is saved as a **network secret** for `mockers-shop.myshopify.com`. The proxy injects `X-Shopify-Access-Token`. Never paste or commit tokens.
- Scripts read `SHOP`/`TOKEN` env vars. Run them with a placeholder token:
  `SHOP=mockers-shop.myshopify.com TOKEN=proxy-injected python3 <script>.py`
- Admin API version used: `2026-07` (GraphQL). Orders are readable for the last 60 days only.
- The token is broad (orders, customers, payments); the owner was advised to narrow its scopes.
- `pull_reports.py` (read-only) refreshes `reports/live_products.csv` and 60-day sales aggregates (`reports/sales_*`).
- Do NOT use the ShopMCP connector (it points at a different store, qlegystore). Use the Admin API directly.

## Working rules from the owner
- **Live store: plan and advise only.** No changes without explicit approval. Scripts: dry run first (`--run` executes).
- Be economical: no repeated history checks or long re-analysis.
- Customer data: never commit to the repo.

## Catalogue facts
- Product types: Hoodie (1,599 EGP, compare-at 2,150 since 29 Nov), Sweatshirt (1,499, compare-at 1,999 since 29 Nov), Oversized Heavy Premium (930, compare-at 1,100), Oversized Light-Soft (778, compare-at 1,100), Regular Fit T-Shirt (679, compare-at 800). Options: `Color`, `Size` (XS–2XL).
- Hoodie colours: Black, Purple, Aegean Blue, Iron Grey, Offwhite.
- Print on demand: variants untracked + CONTINUE policy, so everything shows as in stock. `close_hoodie_2xl.py` closes 2XL; it is NOT applied on live (all sizes sellable as of 26 Nov 2026).
- In stock (owner, Nov 2026): hoodies, sweatshirts, oversized tees, regular tees, black thermal flasks (100 per design, 4 designs), bucket hats (12 total). Beach towels, duffle bags and sweatpants are live but not on the stock list.
- Product titles renamed 29 Nov 2026: "<DESIGN> Oversized Hoodie" / "<DESIGN> Oversized Sweatshirt" (160 products; product type, handles, collections unchanged; script rename_oversized.py). Display names: snippet mk-garment-name maps Hoodie→Oversized Hoodie, Sweatshirt→Oversized Sweatshirt; collections hoodie/sweatshirt/hoodies/hoodies-26 titled "Oversized …"; main-menu + quick-shop say Oversized Hoodies/Sweatshirts; tags "Oversized Hoodie"/"Oversized Sweatshirt" added. Note: the owner browsing from a non-Egypt market sees +25% prices (market uplift), Egypt sees 1,599/1,499.
- Flasks (owner 29 Nov): ALL 5 flasks 550 EGP, compare-at 750. DON'T ASK flask updated live; 3 new flasks HYDRATED. NOT HEALED / STILL THIRSTY FOR BETTER DAYS / POUR DECISIONS PUBLISHED 29 Nov (duplicates of DON'T ASK: cover = horizontal text on dark, mockup = matte black flask on a background matching the ink colour). Stock: 100 per design (tracked, DENY when sold out). 5th flask LIQUID DECISIONS / SOLID REGRETS (slide 16, white ink, one sentence per side: front/back mockups on off-white bg, dark horizontal cover) PUBLISHED 29 Nov, handle liquid-decisions-flask, 550/750, stock 100.
- Draft test product "Waleed" (15 variants, 100 EGP) was created on live 26 Nov 2026.
- New designs BOOOOOBS! + NICE TRY CHINA! (hoodie + sweatshirt) PUBLISHED 29 Nov (Online Store, POS, FB & IG, TikTok). NICE TRY CHINA has all 5 colours (Offwhite uses the owner's dark artwork); BOOOOOBS Offwhite is off sale until a dark version exists.
- New designs AMERICAN IDIOT (slide 10, all colours) + SAME SHIT DIFFERENT YEAR (slide 11 black ink on Offwhite, slide 12 sage ink on darks) PUBLISHED 29 Nov on all channels (hoodie + sweatshirt, 20 mockups, covers = slides 10/11). PRICE_BOOK now carries compare-at 2150/1999.

## Status (26 Nov 2026)
- Last 60 days: 42 orders, EGP 70k, AOV 1,676, 74% COD, 76% Cairo, 29% repeat, Instagram is the top source. No orders since 13 Nov.
- Desktop checkout tested to the payment step: works. Two card options shown (possible duplication).
- Customer reviews (5 Instagram DM screenshots, owner said no blurring) live 29 Nov: section mk-story-reviews (4:5 cards, tap to open) on every product page right under the buy box (templates/product.json mk_reviews_pdp) and on the homepage after the winter collection (mk_story_reviews). Images in Files: mockers-review-1..5.jpg. Add more by uploading and adding Story blocks.
- Goal: EGP 500k orders in 3 weeks. See `GROWTH_PLAN.md` for maths, fixes, the 3-campaign Meta structure and kill/scale rules.
- **Orders stopped 13 Nov: diagnosis (26 Nov).** Checkout is NOT broken: mobile EG checkout tested (Cairo shipping EGP 80, card/Paymob/COD load) and a real COD test order #2418 (Waleed) went through, then was cancelled (no notify). Cause is demand: Egypt sessions -23% and add-to-cart rate 5.5% to 3.2% (30 Oct-12 Nov vs 13-26 Nov). Extra US/BR/CO traffic is mostly bots/tests. 12 Nov changes: international markets opened (Gulf, Europe, Pakistan active) + theme snippets mk-market-test / mk-currency-hint / mk-intl-cod-notice (non-EG only). WhatsApp chat app embed is disabled on live. Open questions to owner: did ads/IG posting slow ~10-13 Nov, did prices/product pages change.
- **Meta Ads connector is connected** (claude.ai connector "Meta Ads"). Ad account in use: "Business Monkeys - Mockers Insights" (3483104991977055, EGP). Other two accounts (21584166, The Monkey Temple) had no spend.
- **Root cause of the order drop (Meta, 26 Nov):** best campaign "10/26/2026" (5,337 EGP spend, 13 pixel purchases, ~410 EGP/purchase) was switched off on 12 Nov. Replacements (11/12 sales, 15 Nov Awareness/Engagement/Catalog, 19 Nov "Mac Comedian") spent ~3,850 EGP with 0 purchases; awareness/engagement bought cheap junk clicks. Since 24 Nov nothing delivers: "Mac Comedian" is ACTIVE but blocked by `account_spend_limit_reached` (raise in Meta Billing settings).

## Brand & audience (owner, 26 Nov 2026)
- Audience 25-45; witty, well-read, pop-culture literate (movies, series, music, politics, memes, books). Design IS the product: ads/images must show the print large and readable.
- Value: quality high for the price. Inspirations: Threadless, TeePublic. Local competitors whose audience we want: inyourshoe.com, kaicollections.com, theinkjection.com (and similar).
- In stock to sell: hoodies, sweatshirts, regular tees, oversized tees (heavy + light-soft), bucket hats, duffle bags, flasks only.
- Customers cluster in New Cairo / Fifth Settlement, Sheikh Zayed, Maadi, Zamalek.
- Budget is very tight: test everything before spending; calculate creative quality and risk first.
- Paid baseline (Meta, 27 Sep-26 Nov): 28.2k EGP spend -> 38 attributed purchases, 56.6k EGP (ROAS 2.0); store total 70.4k (blended 2.5x). Best ad sets ran 4.1-4.6x ROAS at ~355-410 EGP/purchase.
- **12-month view (Nov 2025-Nov 2026, Meta spend vs Shopify total sales):** 249.8k spend -> 1.155M sales, 754 orders, blended 4.6x. Peak Mar-May 2026 at 6.7-8.3x (Mar: 11.8k -> 98.6k), Dec 2025 5.9x (30.1k -> 179.2k). Decline from Jun (spend up to 38.6k in Jul, CPM 80 -> ~158 by Sep-Oct, constant relaunches) to Nov 1.6x. Feb (1.8k spend) still made 12.3k: organic floor ~12k/month.
- Best ad ever: video "Ad 3 vd - Copy" (campaign "Old Vid | Camp | 3/18/26 - S", creative 1678137513518396, "Summer Sale" video): 22.2k -> 116 purchases, 171k, CPA 192, CTR 4.15%. Other winners are videos too (Oversized "Perfect Everyday Tees" CTR 4.3%, New Reel 4/29 CPA 319, Caps CPA 228, Hoodies catalogue CPA 260).
- Pixel "Mockers Pixel" 262349110220793: server events on, Purchase EMQ 8/10; upper-funnel EMQ ~5, fbc coverage 5-8%.
- Competitors (Ad Library, 26 Nov): In Your Shoe and KAI Collections running many Black Friday sale ads; The Inkjection 1 ad.
- **Tee cost (owner, 28 Nov): any t-shirt 400 EGP incl. print + packaging.** Offers live 28 Nov: free shipping Egypt (no min), free tee with 2,990+ of hoodies/sweatshirts, 200 EGP off for an IG post + tag (no minimum, applied manually via DM). WhatsApp parked.
- **Unit cost (owner, 27 Nov):** ~450 item + 30 print + 35 packaging = ~515 EGP per item, about the same for all products. Gross margin per item: Hoodie ~1,084, Sweatshirt ~984, Oversized Heavy ~415, Light-Soft ~263, Regular tee ~164. Avg order ~1.6 items -> ~840 EGP margin before delivery/COD costs -> break-even ~840 EGP per order from ads, break-even return ~2x. Ads should push hoodies/sweatshirts; tees only as add-ons (no tee-only discounts).
- **Owner answers (27 Nov):** COD refusals ~5-10%; delivery EGP 80, max 4-5 days; no in-house content production right now (Claude to make creatives from the product-picture library and references); IG @mockers.eg ~6,500 followers, 5-8 posts/week, but organic engagement is tiny (most posts 0-9 likes); 500+ past customers in courier sheets (Google Sheets "2H X Mockers" ~600 rows, "JEX ORDERS" ~290 rows; never copy into the repo); no spend without a risk-capped plan; target still 500k, this is a 10k test.
- The 30.6s reel (video 27146229395058380 = 1488473686622032 = 2864483163914925, same file) powered the 3 best ads (~177 purchases). 6.6s reel 1700754514548888 ("SPECIAL DISCOUNTS", New Reel 4/29) did 52 purchases at CPA 319.
- **Mockup rule (owner, 27 Nov): small/medium chest prints ONLY, matching the owner's Canva sizing** (deck: print width ~16-19% of model height, top of print ~44-46% down the model). Never scale up. Mockups are built from the original Canva artwork pages (real fonts, no retyping, no AI) on blank model photos from the Ultra-Realistic deck (DAHUzYk1siQ). White-ink designs stay unavailable on Offwhite. New products are created as Draft first.
- **Ink/garment contrast rule (owner, 27 Nov, ALL seasons and garments):** dark-coloured designs never go on dark garments; bright/white (fully or partly white) designs never go on White/Offwhite. Examples: Capitalism, Paranoid, Humans Without Humanity = no White/Offwhite. ADHD, FAIL, VEGANISM = no dark colours. Exceptions (owner 29 Nov): INTO-RESTING has a white-text dark artwork (all colours; Purple hoodie added 29 Nov); TRY ME is available on ALL colours (Veganism and Diet Joke are White/Offwhite only).
- **Placement rule (owner, 27 Nov):** size AND position must copy the owner's own mockups of the same design (Canva deck pages / existing product images), measured relative to the garment (neckline + chest width), not a fixed global size. Compare every new mockup side by side with the owner's reference before uploading. Feedback so far: Nicest Asshole size perfect but too high on sweatshirts / a bit low on hoodies; WTF size perfect but too low; I'm Not Judgemental too high and a bit small on sweatshirts.
- **Mockup lessons (owner feedback 28 Nov):** (1) Never trust a single measured reference: lifestyle photos (hands, phones, pockets) fooled the detector (Andy hoodie came out huge, Breaking Sad hoodie low). Use `measure_placement.plausible()`; else fall back to the same design's other garment or a clean studio ref. (2) Prints start ~0.19-0.21 x chest width below the neckline on both garments; 0.27+ reads as too low (Palestine, Breaking Sad). (3) Some of the owner's OLD mockups are too big (Trans-parent needed -35%, Pros & Cons -30%): cap print area (w² x aspect) at ~0.075 and width at 0.45 of chest. (4) Check every image visually next to the owner's ref before sending. (5, 29 Nov) Some Canva pages have a coloured background (not transparent): border-only removal left that colour INSIDE letters (TRY ME teal; Led Zep/Nudism pink, Must Be AI/Sorry Princess navy, Millennials/Tequila black). Always zoom into letter holes (O, A, D, e) on a grey test background. (6, 1 Dec) Model rule: no head-scarf/hijab models. Tee models are AI-generated blanks (Canva) recoloured with recolor_blank.py; prints are always the real Canva artwork. Heavy Premium sleeves end ~1/3 down the upper arm. (6b) Garments must look solid: run clean_garment.py on blank models (not sw_Offwhite: its mask catches the background). Veganism Purple hoodie + Dark Blue sweatshirt taken off sale (28 Nov).

## Key docs
`GROWTH_PLAN.md`, `MEDIA_BUYING_PLAN.md` (Dec 2026 10k test: offers live on store 28 Nov, Meta campaigns DEC26 A/B/C PUBLISHED 29 Nov, 400 EGP/day; owner topped up 1,800 EGP prepaid 29 Nov; monitored twice daily 10:47 + 21:47 Cairo via scheduled task, kill rules applied automatically, budget raises need owner OK), `MOCKERS_CATALOGUE_PLAYBOOK.md`, `MIGRATION_PLAN_LIVE.md`, `catalog-build/`, `reports/live_products.csv`.
