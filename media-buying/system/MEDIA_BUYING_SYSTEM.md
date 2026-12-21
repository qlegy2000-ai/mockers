# Mockers AI Media Buying System: architecture

Status 21 Dec 2026: **installed and offline-tested in Claude Code; not connected to Meta; not scheduled.** Mode: read-only analysis and draft proposals.

## Layers
```
Owner (approves every live change, spend and access)
   |
mockers-media-buying-director  ← orchestrates, applies hard rules, 13-field recommendations, review lenses
   |-- mockers-profitability-analyst (profit_calc.py)     -- ads-math (Claude Ads CLI)
   |-- ads (Claude Ads 3.0.0: audit/plan/monitor/experiment/report, claude-ads-core CLI)
   |-- ad_level_diagnostics.py (ad-level labels, fatigue, platform vs shop reconciliation)
   |-- mockers-creative-analyst  -- ad-creative, copywriting, video, image, competitor-ad-spy
   |-- mockers-egypt-market      -- marketing-psychology, customer-research, offers, pricing
   |-- measurement               -- conversion-tracking, analytics, attribution, ads-server-side-tracking
   |-- site                      -- cro
   '-- operations                -- marketing-loops, social, influencer-marketing, mkt-ads (advisory)
Data (read-only): Shopify Admin API (proxy token) → media-buying/private (raw, git-ignored) → media-buying/data (aggregates)
                  Meta: BLOCKED until owner provides export or signs in to a read-only connector
Shared context:   .claude/product-marketing.md  (+ media-buying/mockers/MOCKERS_MARKETING_CONTEXT.md)
Memory:           media-buying/data/decision_register.csv (+ MOCKERS_MARKETING_DECISION_REGISTER.md)
```

## Hosts
| Host | What works | What does not |
|---|---|---|
| Claude Code (this repo, cloud or local) | All 58 skills from `.claude/skills/`; Claude Ads CLI after the one-line venv rebuild; Shopify read-only scripts; tests | Meta data until access is granted; scheduling from an ephemeral container |
| claude.ai Project "Mockers" (chat) | Markdown skills if uploaded as ZIPs; Claude Ads Markdown-only skill ZIP | Python scripts and CLI (no runtime), Shopify proxy token. Installing here does **not** sync there |
| Cowork / Desktop | Same as Claude Code if this repo is opened | Not verified in this session |

## Brand isolation
All Mockers data lives under `media-buying/` and `.claude/product-marketing.md` in this repo. A second brand (e.g. Aqua Pal) gets its own repository or its own `<brand>/` data folder and context file; the `mockers-*` skills are Mockers-specific and must not be reused for another brand without copying and renaming.

## Directory map
See `media-buying/README.md`.
