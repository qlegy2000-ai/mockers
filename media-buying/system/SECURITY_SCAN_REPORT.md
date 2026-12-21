# Security scan report

Date: 21 Dec 2026 · Scanner: NVIDIA SkillSpector v2.14.0 (commit `507556b`), installed from its tagged source into an isolated venv (scratch area, not the repo).
Mode: `skillspector scan <dir> --no-llm --format json` (static analysers + YARA + AST/taint). **No LLM analysers were run** and no files or business data were sent to any third party. Raw JSON reports stayed in the session scratch area; they contain only the public third-party code paths.

Every HIGH/CRITICAL finding was opened and read by hand. A scan pass is not proof of safety; a scan flag is not proof of danger.

## Results
| Component | Files (exec) | Scanner verdict | Manual triage | Decision |
|---|---|---|---|---|
| Claude Ads `plugins/paid-ads` | 188 (38) | CRITICAL / DO_NOT_INSTALL; 7 HIGH, 130 MEDIUM; coverage 98.9% (2 files partially parsed) | HIGH = its own secret-redaction regexes (`redaction.py` 21–48), a protected-filenames list (`url_utils.py` 741) and an API-version note. MEDIUM "agent snooping" (67) are in `manage_install.py`, which by design writes to the skills folder. Network calls: `fetch_page.py` (guarded, SSRF checks), `generate_image.py` (Stability/other providers, only when invoked with a key). Default policy `read-only`, live writes need owner approval, idempotency, rollback (`control-plane/manifests/safety-policy.json`). Optional Cockpit hook (`mods/claude-ads-cockpit/hooks`) **not installed**. | Installed. `/ads generate` (image API) and any write capability stay unused: no keys provided. |
| 19 marketingskills | 2–75 each | 13 SAFE; `cro` CAUTION; `ads`, `attribution`, `ad-creative`, `conversion-tracking`, `marketing-loops` DO_NOT_INSTALL | All HIGH/CRITICAL are prose keyword matches, e.g. "Swap rules" (memory poisoning), "never judge the last three days" (anti-refusal), "Arsenic / Cadmium / Lead" in a sample supplement ad (prompt injection), "access token" in CAPI docs (privilege escalation). Executables: GTM/JS form snippets and two Python recipe builders in `conversion-tracking` (reference assets, not auto-executed); `cro/scripts/screen-counts.mjs` (local). No hooks, no MCP config, no install scripts. | Installed. |
| competitor-ad-spy | 3 | SAFE | Instruction-only. Risks: promotes a third-party webinar link inside generated reports; India-specific benchmarks; treats ad longevity as performance proof. | Installed with a logged local patch (`SKILL.md` line 90 + description); `references/branding.md` removed. Original kept in session backup. |
| fb-ad-intel | 6 (3) | SAFE (2 MEDIUM) | `install.sh` installs unpinned PyPI packages (`faster-whisper`, `static-ffmpeg`, …); `pipeline.py` downloads ad media and runs `ffprobe` via subprocess; relies on browser-scripted scraping of facebook.com. | Not installed (fallback, staged in scratch only). |
| ad-spy-skill | 4 (2) | CRITICAL / DO_NOT_INSTALL | Confirmed: `scrape.sh` runs `npx agent-browser` (unpinned remote package at run time); `transcribe.py` loads `~/.claude/ad-profiles/.env` into the environment and posts audio to `api.openai.com`. No licence file. | **REJECTED.** |
| 4 custom mockers-* skills | 1–2 each | 2 SAFE, 1 SAFE after removing test `__pycache__`, 1 CAUTION | Remaining HIGH: "Never judge the last 3 days" (anti-refusal keyword). Scripts are stdlib-only, no network. | Installed. |

## Least privilege and secrets
- Shopify: proxy-injected token; scripts send a placeholder. The new extractor refuses any GraphQL document containing `mutation` (tested) and requests no names, emails, phones or street addresses. The token itself is broader than needed (orders, customers, payments). **Recommendation stands: owner narrows it to `read_orders`, `read_products`, `read_analytics`.**
- Meta: no token in the session; the Meta Ads connector needs owner sign-in. Nothing mutation-capable was enabled.
- No secrets were written to any file (guardrail test scans committed data and docs for emails, Egyptian phone numbers, Shopify and Meta token shapes).
- Network hosts that were refused during site checks (connect.facebook.net, clarity.ms) were **not** requested to be opened.

## Limits
- Static mode only; LLM semantic analysers off. Dependency (PyPI) inspection off.
- Claude Ads' managed venv was installed from its hash-locked `requirements.lock`; the hashes were verified by pip, but the packages themselves were not audited.
- Unsigned upstream releases; integrity relies on GitHub HTTPS and pinned commits.
