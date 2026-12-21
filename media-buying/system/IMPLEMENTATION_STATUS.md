# Implementation status (21 Dec 2026)

Labels: **Done+verified** (evidence in VALIDATION_REPORT) · **Done (file exists, behaviour unverified)** · **Blocked** · **Not started**.

| Work item | Status | Evidence | Owner of next step |
|---|---|---|---|
| Environment discovery and backup | Done+verified | INSTALLATION_LOG.md | — |
| Existing knowledge audit (repo) | Done | MOCKERS_EXISTING_KNOWLEDGE_AUDIT.md | — |
| Existing knowledge audit (claude.ai Project "Mockers") | **Blocked** | Not reachable from Claude Code | User: export Project notes to the repo |
| Security review of 5 candidate sources | Done+verified (static) | SECURITY_SCAN_REPORT.md | — |
| Claude Ads 3.0.0 install + CLI | Done+verified | 1,573 upstream tests pass (6 failures explained); release checksums OK; diagnose run; behaviour test T05 | — |
| claude.ai upload package | Built; upload not done | dist/claude-ai/ | User |
| TikTok assessment | Done: not now, gate defined | mockers/MOCKERS_TIKTOK_ASSESSMENT.md | — |
| 19 marketing skills + competitor-ad-spy | Done; 5 behaviour-tested in fresh sessions (mkt-ads, ad-creative, conversion-tracking, ab-testing, competitor-ad-spy), rest unverified | tests/behaviour/results.csv | — |
| ad-spy-skill | Rejected | security gate | — |
| FB Ad Intel | Not installed (fallback) | staged only | — |
| 4 custom skills | Done+verified (unit tests for 2; behaviour tests for all 4) | tests/, tests/behaviour/ | — |
| Shared context + routing | Done | `.claude/product-marketing.md`, routing matrix | — |
| Shopify read-only extract + aggregates | Done+verified | data/*.csv | — |
| Website audit (public, read-only) | Done+verified, incl. mobile checkout to the shipping step (no order placed) | root cause RC-04 (corrected), RC-05 | — |
| Meta live data / historical Meta audit | **Blocked** | MD-01, MD-02 | Owner |
| Profitability baseline | **Blocked** | MD-03, MD-04 | Owner |
| Root-cause analysis | Done (evidence-limited) | MOCKERS_ROOT_CAUSE_ANALYSIS.md | — |
| Recovery plan, creative matrix, experiment backlog | Done (drafts) | mockers/*.md, data/*.csv | Owner approval |
| Dashboard | Template only | PERFORMANCE_DASHBOARD_TEMPLATE.md | Owner: approve a Google Sheet if wanted |
| Scheduling (daily/weekly) | **Blocked** | ephemeral container; no Meta data; no owner authorisation | Owner |
| Claude Ads runtime in future sessions | Manual step | INSTALLATION_LOG.md step 1 (dry-run verified) | Next session / environment setup script |
