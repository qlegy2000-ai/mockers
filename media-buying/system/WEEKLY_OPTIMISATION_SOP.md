# Weekly, creative-cycle and monthly workflows

Scheduling status: **BLOCKED.** This container is ephemeral, Meta data is not connected, and the owner has not authorised scheduled runs. Run manually: open a Claude Code session on this repo and say "run the weekly Mockers review".

## Weekly (Monday, 60 min)
1. Refresh data (daily SOP step 1) with a 7- and 30-day window.
2. Reconcile: Meta purchases and value vs Shopify orders with Meta UTMs (both conventions: numeric IDs and `dec26`-style names), vs courier delivered/collected counts.
3. `claude-ads-core diagnose <meta_export.csv> --platform meta --currency EGP --business-revenue <Shopify net> --gross-margin <from profitability>` for MER, over-claim and controls.
4. `ad_level_diagnostics.py` for ad labels; update `data/creative_taxonomy_template.csv` rows.
5. Rank products: refresh `data/product_performance_matrix.csv`.
6. Read experiment readouts; apply decision rules written *before* launch.
7. Competitors: `competitor-ad-spy` on the named rivals (when the list exists).
8. Proposals: allocation changes and new tests, 13-field format; update decision register with actual outcomes of last week's approved items.

## Creative cycle (every 2 weeks)
Research (customer comments, reviews, Instagram DMs themes, competitor gaps) → 6–10 original concepts across ≥3 hook families → policy/IP check → briefs with fixed success metric → static-first test → evaluate only after the evidence rule is met.

## Monthly
30/90-day trend (90-day needs a Shopify export: API shows 60 days) · channel mix (Meta, Instagram organic, Google, direct) · delivered revenue and contribution · cash constraints · scaling candidates · lessons into the decision register · recommendation accuracy (proposals whose outcome was measured, and whether the expected direction held).
