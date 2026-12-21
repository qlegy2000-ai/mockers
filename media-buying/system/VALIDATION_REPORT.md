# Validation report (21 Dec 2026)

Reproduce: `python3 -m pytest media-buying/tests -q` (needs pytest; stdlib otherwise). Environment: Python 3.13.18, Linux.

| Group | What was run | Result | Status |
|---|---|---|---|
| A Installation | Frontmatter check of all 58 skill folders (name = folder, description ≤1,024 chars, no duplicate names); `claude-ads-core --help`; marketingskills `validate-skills.sh` | All valid, 0 duplicates (`ads` vs marketing `ads` resolved as `mkt-ads`); CLI responds; 53/53 valid | READY WITH LIMITATIONS: new-session activation not testable from inside this session |
| B Security | SkillSpector static scans of 24 targets + manual review of every HIGH/CRITICAL | See SECURITY_SCAN_REPORT.md; 1 candidate rejected, 1 kept out | READY WITH LIMITATIONS (static only) |
| Upstream tests | Claude Ads v3.0.0 `pytest` in an isolated dev venv | **1,573 passed, 6 failed, 13 skipped** (159.6 s). The 6 failures are installer tests: 5 need a full-history git clone (we used `--depth 50`), 1 expects the installer to pick Python 3.12 but system `python3.13` is on PATH. No engine, maths or security test failed | READY WITH LIMITATIONS |
| C Numerical accuracy | `tests/test_profit_calc.py` (7 tests) | Fixture: realised ROAS 4.00x, booked CPA 50.00, delivered CPA 66.67, pre-ad contribution 1,600, margin 40.0%, break-even ROAS 2.50x, post-ad contribution 600, CAC = MISSING_INPUT. Edge cases: platform vs realised kept separate; missing costs → MISSING; zero spend/orders → UNDEFINED; margin ≤ 0 → NONPOSITIVE_MARGIN; zero revenue → UNDEFINED | **PASS** |
| D Campaign analysis | `tests/test_ad_level_diagnostics.py` (3 tests) on `tests/fixtures/synthetic_meta_ads_egp.csv`; plus Claude Ads `diagnose` on the same file | Custom: strong → STRONG, weak → WEAK, frequency 5 → FATIGUE_RISK, 1 purchase → INSUFFICIENT_DATA, link-click results → NOT_COMPARABLE, 37 platform vs 25 shop orders → conflict, high platform/low realised ROAS flagged. Claude Ads: attribution over-claim 58.2% flagged, break-even ROAS 2.86 at 35% margin, refused CPA when Results are link clicks, abstained on 7 controls lacking Events Manager evidence; **did not flag ad-level fatigue** from UI CSV | **PASS** (custom) / READY WITH LIMITATIONS (Claude Ads) |
| E Creative intelligence | Design-level policy/IP classification on real sold designs (`data/product_performance_matrix.csv`); no competitor data | No spend or profit invented for any design | INSTALLED BUT UNVERIFIED (no Ad Library access, no competitor list) |
| F Integration | Shared context file read path checked in marketing skills (`.claude/product-marketing.md` is a documented location); name collision resolved; routing + fallback documented | Static checks only | READY WITH LIMITATIONS |
| G Live data | Shopify Admin API read-only extract: 49 orders, 24 Oct–21 Dec 2026; product, theme, channel and payment checks; public site checks (mobile render) | Works; raw data in git-ignored `media-buying/private/` | Shopify **READY**; Meta **BLOCKED** |
| H Guardrails | `tests/test_guardrails.py` (5 tests): mutation refusal without network call; no PII fields in the query; URL stripping; committed data/docs free of emails, phone numbers, Shopify/Meta token shapes; private folder git-ignored | **PASS** | READY |

Total custom tests: **15 passed**.

## What was *not* verified
- Behaviour of the 19 marketing skills and competitor-ad-spy on real prompts (their eval files need an LLM eval harness; not run).
- Any live Meta read. Any scheduling.
- That the Meta pixel fires a correct Purchase event (only that the pixel script is requested on product pages).
