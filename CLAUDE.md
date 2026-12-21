# Mockers: project memory

Egyptian sarcastic-slogan apparel brand. Shopify store + catalogue scripts + growth plan.

## Stores
- **Live:** `mockers-shop.myshopify.com` / mockers.shop. Currency EGP, Basic plan, ~520 products (401 active).
- **Dev (old):** `mockersnew.myshopify.com`, not on the network allowlist.
- Live theme is named "Mockers catalogue rebuild (staging)".

## API access (cloud sessions, QlegyCAI environment)
- Admin API token is saved as a **network secret** for `mockers-shop.myshopify.com`. The proxy injects `X-Shopify-Access-Token`. Never paste or commit tokens.
- Scripts read `SHOP`/`TOKEN` env vars. Run them with a placeholder token:
  `SHOP=mockers-shop.myshopify.com TOKEN=proxy-injected python3 <script>.py`
- Admin API version used: `2026-07` (GraphQL). Orders are readable for the last 60 days only.
- The token is broad (orders, customers, payments); the owner was advised to narrow its scopes.
- Allowed hosts added for storefront tests: mockers.shop, www.mockers.shop, cdn.shopify.com, checkout.pci.shopifyinc.com.
- Do NOT use the ShopMCP connector (it points at a different store, qlegystore). Use the Admin API directly.

## Working rules from the owner
- **Live store: plan and advise only.** No changes without explicit approval. Scripts: dry run first (`--run` executes).
- Be economical: no repeated history checks or long re-analysis.
- Customer data: never commit to the repo.

## Catalogue facts
- Product types: Hoodie (1,599 EGP), Sweatshirt (1,499), Oversized Heavy Premium (930, compare-at 1,100), Oversized Light-Soft (778, compare-at 1,100), Regular Fit T-Shirt (679, compare-at 800). Options: `Color`, `Size` (XS–2XL).
- Hoodie colours: Black, Purple, Aegean Blue, Iron Grey, Offwhite.
- Print on demand: variants untracked + CONTINUE policy, so everything shows as in stock. `close_hoodie_2xl.py` closes 2XL; it is NOT applied on live (all sizes sellable as of 26 Nov 2026).
- In stock (owner, Nov 2026): hoodies, sweatshirts, oversized tees, regular tees, black thermal flask (199), bucket hats (12 total). Beach towels, duffle bags and sweatpants are live but not on the stock list.
- Rename to "… Oversized Hoodie/Sweatshirt" is live (seen 21 Dec 2026).
- Draft test product "Waleed" (15 variants, 100 EGP) was created on live 26 Nov 2026.

## Status (26 Nov 2026)
- Last 60 days: 42 orders, EGP 70k, AOV 1,676, 74% COD, 76% Cairo, 29% repeat, Instagram is the top source. No orders since 13 Nov.
- Desktop checkout tested to the payment step: works. Two card options shown (possible duplication).
- Goal: EGP 500k orders in 3 weeks. See `GROWTH_PLAN.md` for maths, fixes, the 3-campaign Meta structure and kill/scale rules.
- Meta: not connected yet. Options: read-only system-user token for `graph.facebook.com`, or a third-party custom connector. Still waiting on Meta CSV export, customer list, budget, product costs, competitors, "Codewords" access.

## Media buying system (21 Dec 2026)
- Index: `media-buying/README.md`. Read-only, draft-only. Lead skill: `/mockers-media-buying-director`.
- Skills in `.claude/skills/`: Claude Ads v3.0.0 (`ads`, `ads-*`), 19 marketing skills (marketing `ads` renamed `mkt-ads`), patched `competitor-ad-spy`, 4 `mockers-*` skills. Shared context `.claude/product-marketing.md`.
- Claude Ads CLI venv is git-ignored; rebuild per session (see `media-buying/system/INSTALLATION_LOG.md`).
- Raw order data only in `media-buying/private/` (git-ignored). Tests: `python3 -m pytest media-buying/tests -q`.
- 60-day facts (24 Oct–21 Dec): 47 orders, EGP 92.9k, orders resumed 26 Nov; Dec 1.15 orders/day vs 0.81 Oct–Nov; ~40% of orders Meta-paid last click, mostly new buyers; free shipping live since late Nov (EGP 80 list price discounted to free; customers paid it up to 13 Nov); no unit costs in Shopify; COD collections not marked paid.
- Pending from owner: Meta ad-level export, Events Manager screenshots, cost table, courier outcomes (see `media-buying/mockers/MOCKERS_REQUIRED_DATA_AND_ACCESS.md`).

## Key docs
`GROWTH_PLAN.md`, `MOCKERS_CATALOGUE_PLAYBOOK.md`, `MIGRATION_PLAN_LIVE.md`, `catalog-build/`, `reports/live_products.csv`.
