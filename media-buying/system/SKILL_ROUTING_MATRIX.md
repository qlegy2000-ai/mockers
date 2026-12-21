# Skill routing matrix

Orchestrator: `mockers-media-buying-director`. Invocation: slash command `/<name>` or automatic by description. Skills under `ads-*` are Claude Ads sub-skills, normally reached through `/ads <command>`.

| Skill | Role | Inputs | Outputs | Depends on | Platforms | Limitations | Conflicts / resolution | Fallback |
|---|---|---|---|---|---|---|---|---|
| ads (Claude Ads) | Lead for audits, budget math, monitoring, experiment design, reports | Meta/Google UI CSV, API JSON, business revenue, margin | Findings with evidence, MER/nCAC, health score (≥60% evidence gate) | `.venv` CLI for deterministic math | Tier 1 Meta/Google; others advisory | UI CSV aggregates to campaign; abstains when Events Manager signals missing | Leads over `mkt-ads` | `mkt-ads` + manual maths |
| mkt-ads | Second opinion on paid strategy | Context file | Advice | product-marketing context | Google, Meta, LinkedIn | No runtime | Advisory only; disagreement logged in decision register | — |
| mockers-media-buying-director | Orchestration, hard rules, 13-field recs | All data in `media-buying/data` | Recommendations, review summary | all below | Meta first | Single-agent lenses are not independent votes | Final arbiter, evidence decides | — |
| mockers-profitability-analyst | Contribution, break-even, CPA, ROAS separation | Costs, delivered orders, spend | Metrics with explicit MISSING/UNDEFINED | `profit_calc.py` | any | Costs MISSING today | Overrides `ads-math` only on cost basis (Mockers costs) | `ads-math` |
| ad_level_diagnostics.py | Ad-level labels, fatigue, reconciliation | Meta ad-level CSV | Proposed labels | target CPA from profitability | Meta | Needs purchase-optimised rows | Complements Claude Ads | Claude Ads `ads-creative` fatigue check |
| conversion-tracking | Pixel/CAPI/event review | Events Manager evidence, site | Gap list, fixes (draft) | analytics | Meta, Google, TikTok | Cannot see Events Manager | Leads measurement | `ads-server-side-tracking` |
| analytics | Data quality, GA4 | Site, exports | Tracking plan | — | GA4 | GA4 not installed on site | — | — |
| attribution | Reconcile platform vs shop | Meta + Shopify | Reconciled view | analytics | any | Needs Meta export | Leads on MER vs ROAS reading | Claude Ads MER reconciliation |
| ab-testing | Experiment design | Hypothesis, volume | Test plan, readout rule | — | any | Low volume limits power | Leads test design | `ads-test` |
| mockers-creative-analyst | Taxonomy, quadrants, policy/IP check, briefs | Ad export, designs | Creative matrix, briefs | ad-creative | Meta | No creative-level data yet | Leads Mockers creative | `ads-creative` |
| ad-creative / copywriting / video / image | Concept and copy generation | Brief | Variants | product-marketing context | any | Generic until Mockers data | Subordinate to policy check | — |
| competitor-ad-spy (patched) | Competitor ad patterns, gaps | Competitor names, Ad Library | Unbranded report | Meta Ad Library access | Meta | No competitor list; facebook.com not reachable from this container | Primary competitor tool | `competitor-profiling` with owner-supplied screenshots |
| mockers-egypt-market | Egypt fit, Arabic copy, COD | Brand data | Localised copy, hypotheses | customer-research | — | No local research yet | Leads localisation | marketing-psychology |
| cro / offers / pricing | Site and offer friction | Site, analytics | Fix list, offer tests | — | Shopify | No session analytics access | cro leads site | — |
| marketing-loops | Recurring workflows | SOPs | Loop definitions | — | — | Scheduling BLOCKED | — | Manual weekly run |
| social / influencer-marketing / customer-research / product-marketing / competitor-profiling / marketing-psychology | Supporting | Context | Plans | — | — | — | — | — |

## Contradiction protocol
1. State both positions with their evidence. 2. Prefer the one backed by Mockers' own data over generic benchmarks. 3. If neither has evidence, convert to an experiment in `data/experiment_backlog.csv`. 4. Log in the decision register.

## Unavailable-tool fallback
If the Claude Ads CLI is missing, use `profit_calc.py` and `ad_level_diagnostics.py` (stdlib only) and label results "computed without Claude Ads runtime".
