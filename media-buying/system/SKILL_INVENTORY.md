# Skill inventory: 23 candidates + 4 custom skills

Assessed 21 Dec 2026 in a Claude Code cloud session. Install path for everything below: `/home/user/mockers/.claude/skills/<name>` (project scope, committed to the repo so it travels with every new session).
Status columns are separate, as the mandate requires: **Install · Tests · Live data · Scheduling**.
Score /100 = paid-media 25 · functional accuracy 20 · integration 15 · security 15 · automation 10 · maintenance 10 · cost 5. **u** = untested component scored with uncertainty (capped at half marks). Security is also a hard gate.

## Sources (pinned)
| Src | Repository | Pinned release | Commit | Licence |
|---|---|---|---|---|
| A | AgriciDaniel/claude-ads | v3.0.0 (2 Dec 2026) | `dcb2de5c44cc9b46439b5c5216dc0e08735600d1` | MIT |
| B | coreyhaines31/marketingskills | v2.14.64 (17 Dec 2026) | `90606af73c0848bc7d86e011a2e305c83961e0b3` | MIT |
| C | tenfoldmarc/ad-spy-skill | no release; HEAD | `232a25343f11c92eb9ee463ea200c47b3bf810a7` | none stated |
| D | the-baweja/competitor-ad-spy | v2.0.0 | `73a7654d6ec788398e152ba7873fde7c44b72c45` | MIT |
| E | realbrianhanson/fb-ad-intel | no release; HEAD | `e3efc2766a2e1c8c6b597127c2c8a28a7ac5fa06` | none stated |
| Scanner | NVIDIA/SkillSpector | v2.14.0 | `507556b02a3025923859f9e6bc3b539d46ef8c4e` | Apache-2.0 |

No signatures are published for these releases; Git tags were checked out over HTTPS from GitHub. **Claude Ads v3.0.0 release archives verified (21 Dec):** `paid-ads-3.0.0.zip` (`83ea12c9…c468`) and `paid-ads-3.0.0-claude-ai-skill.zip` (`d0aed5d8…2048`) match the published `SHA256SUMS`, and the installed skill files are identical to the skills in the verified archive (`diff -rq`, no differences). marketingskills and competitor-ad-spy publish no checksums.

## Ranked after testing
| Rank (was) | Skill | Src | Installed as | Install | Tests | Live data | Sched. | Score | Notes |
|---:|---|---|---|---|---|---|---|---:|---|
| 1 (1) | Claude Ads / Paid Ads 3.0.0 | A | `ads` + 33 `ads-*` sub-skills, 2 agents, CLI venv | READY | READY WITH LIMITATIONS (1,573 pass, 6 env-only fails; synthetic Meta run OK) | BLOCKED (no Meta export/connector) | BLOCKED | 86 | UI-CSV path rolls ads up to campaign; ad-level gap covered by custom script |
| 2 (3) | conversion-tracking | B | `conversion-tracking` | READY | READY WITH LIMITATIONS (fresh-session behaviour test passed) | n/a | n/a | 70u | Scanner HIGH/CRITICAL = keyword false positives; JS snippets are reference assets, never auto-run |
| 3 (2) | ad-creative | B | `ad-creative` | READY | READY WITH LIMITATIONS (fresh-session behaviour test passed) | n/a | n/a | 68u | CRITICAL flag = sample ad text ("Arsenic … Lead") in an HTML template; false positive |
| 4 (5) | ab-testing | B | `ab-testing` | READY | READY WITH LIMITATIONS (fresh-session behaviour test passed) | n/a | n/a | 66u | Clean scan |
| 5 (4) | attribution | B | `attribution` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 64u | HIGH = parser limits / prose; false positive |
| 6 (6) | cro | B | `cro` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 63u | `scripts/screen-counts.mjs` reviewed: local text counter, no network |
| 7 (7) | product-marketing | B | `product-marketing` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 62u | Owns the shared context file format (`.claude/product-marketing.md`) |
| 8 (8) | analytics | B | `analytics` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 60u | |
| 9 (9) | offers | B | `offers` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 60u | |
| 10 (12) | competitor-ad-spy | D | `competitor-ad-spy` (locally patched) | READY | READY WITH LIMITATIONS (fresh-session behaviour test passed) | BLOCKED (no competitor list; Meta Ad Library host not allowed) | n/a | 58u | **Primary competitor tool.** Instruction-only, clean scan. Patched: removed third-party branding + promo link, Egypt calibration, longevity caveat |
| 11 (10) | marketing-psychology | B | `marketing-psychology` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 57u | |
| 12 (11) | customer-research | B | `customer-research` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 57u | |
| 13 (14) | copywriting | B | `copywriting` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 56u | |
| 14 (15) | ads (marketing library) | B | **`mkt-ads`** (renamed) | READY | READY WITH LIMITATIONS (fresh-session behaviour test passed) | n/a | n/a | 55u | Name collided with Claude Ads `ads`; namespaced and marked advisory |
| 15 (13) | marketing-loops | B | `marketing-loops` | READY | INSTALLED BUT UNVERIFIED | n/a | BLOCKED | 52u | HIGH = "obfuscated text" heuristic on a catalogue file; reviewed, prose only |
| 16 (17) | pricing | B | `pricing` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 50u | |
| 17 (16) | competitor-profiling | B | `competitor-profiling` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 48u | |
| 18 (19) | video | B | `video` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 46u | |
| 19 (20) | image | B | `image` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 46u | |
| 20 (22) | social | B | `social` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 44u | |
| 21 (23) | influencer-marketing | B | `influencer-marketing` | READY | INSTALLED BUT UNVERIFIED | n/a | n/a | 42u | |
| — (21) | FB Ad Intel | E | not installed (staged only) | BLOCKED | not run | n/a | n/a | 40u | Fallback only. Installer pulls unpinned PyPI packages; downloads competitor video for transcription (copyright/ToS questions); needs browser host access |
| — (12) | Ad Spy (tenfoldmarc) | C | not installed | REJECTED | n/a | n/a | n/a | — | Security gate: runs unpinned `npx agent-browser` remote package, reads `~/.claude/ad-profiles/.env`, uploads audio to OpenAI; scanner CRITICAL (data flow) confirmed on review; no licence |

## Custom skills (built here)
| Skill | Path | Install | Tests | Scan |
|---|---|---|---|---|
| mockers-media-buying-director | `.claude/skills/mockers-media-buying-director/` | READY | READY (Test D, 3 tests) | 1 HIGH keyword false positive ("Never judge…") |
| mockers-profitability-analyst | `.claude/skills/mockers-profitability-analyst/` | READY | READY (Test C + edge cases, 7 tests) | SAFE |
| mockers-creative-analyst | `.claude/skills/mockers-creative-analyst/` | READY | READY WITH LIMITATIONS (behaviour test T08 passed; no live creative data) | SAFE |
| mockers-egypt-market | `.claude/skills/mockers-egypt-market/` | READY | READY WITH LIMITATIONS (behaviour test T09 passed) | SAFE |

**Discovery check:** all 58 skill folders have valid `SKILL.md` frontmatter with `name` equal to the folder and descriptions under 1,024 characters; no duplicate names. **New-session check (21 Dec):** a separate headless `claude -p` process started in the repo listed `ads`, `mkt-ads`, `competitor-ad-spy` and all four `mockers-*` skills. Behaviour tests: see VALIDATION_REPORT.md.

## Leanest effective stack
Daily use needs only: `ads` (+ CLI), `mockers-media-buying-director`, `mockers-profitability-analyst`, `conversion-tracking`, `mockers-creative-analyst`, `ad-creative`, `cro`. Everything else is on call through routing.
