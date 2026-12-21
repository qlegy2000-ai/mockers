# Installation log (21 Dec 2026)

Host: **Claude Code 2.1.354, cloud session** (ephemeral Linux container; repo `qlegy2000-ai/mockers`, branch `claude/affectionate-hamilton-a2s1hb`). Tools found: git 2.43.0, Node 22.23.5, npm 10.9.9, Python 3.13.18, uv 0.11.32. SkillSpector: not present, installed into scratch venv.
Pre-existing: user-level skill `session-start-hook` only; no project `.claude/` folder; no MCP config in repo. Connectors visible: Meta Ads (needs sign-in), PostHog (failed: host not allowed), Canva, Google Sheets, CodeWords, Noon, Claude Docs.

**Why project scope:** user-level `~/.claude` is wiped with the container. Committing `.claude/skills/` to the repo is the only persistence that survives into the next session here. It does **not** sync to claude.ai chat, Cowork or another computer (see MEDIA_BUYING_SYSTEM.md).

## Commands run (in order, exit codes)
| # | Command (abridged) | Result |
|---|---|---|
| 1 | `tar czf scratchpad/backup/root-claude-config-*.tgz -C /root .claude/skills` | 0, backup of user-level skills |
| 2 | `git clone --depth 50` ×6 into `scratchpad/review/<name>/src` | 0 |
| 3 | `git checkout v3.0.0` (claude-ads), `v2.14.64` (marketingskills), `v2.0.0` (competitor-ad-spy), `v2.14.0` (SkillSpector) | 0 |
| 4 | `uv venv --python 3.13 ssvenv && uv pip install <SkillSpector src>` | 0, `SkillSpector v2.14.0` |
| 5 | `skillspector scan … --no-llm` ×24 | see SECURITY_SCAN_REPORT.md |
| 6 | `bash install.sh --source=local --skill-dir=<repo>/.claude/skills --agent-dir=<repo>/.claude/agents --dry-run` | 0, "Would install 180 files" |
| 7 | same without `--dry-run` | 0, 1 main skill + 33 sub-skills + 2 agents; managed venv `runtime-linux-cp313`; manifest `.claude/skills/.paid-ads-claude.manifest.json` |
| 8 | `.claude/skills/ads/.venv/bin/claude-ads-core --help` | 0 |
| 9 | `bash validate-skills.sh` (marketingskills) | 0, "Passed: 53" |
| 10 | `cp -r skills/<18 names> .claude/skills/`; `cp -r skills/ads .claude/skills/mkt-ads` + frontmatter `name: mkt-ads` | 0, collision check passed |
| 11 | copy competitor-ad-spy; patch SKILL.md line 90 + description; delete `references/branding.md` | 0 |
| 12 | create 4 `mockers-*` skills + `.claude/product-marketing.md` | 0 |
| 13 | `.gitignore` += `media-buying/private/`, `.claude/skills/ads/.venv/` | 0 |
| 14 | 21 Dec follow-up: `curl` release `SHA256SUMS` + both ZIPs from github.com; `sha256sum -c` | OK, OK |
| 15 | `diff -rq <verified zip>/plugins/paid-ads/skills .claude/skills` | no differing files |
| 16 | full `git clone` at v3.0.0; rerun 6 failed installer tests | same 6 fail; cause: git 2.43 rejects `checkout --end-of-options` (5), system python3.13 present (1) |
| 17 | `claude -p` in repo: list skills | all expected skills listed |
| 18 | build `media-buying/dist/claude-ai/` upload ZIPs + SHA256SUMS | 0 |

## Paths
- Skills: `.claude/skills/` (58 folders). Agents: `.claude/agents/audit-platform.md`, `audit-cross-platform.md`.
- Claude Ads CLI: `.claude/skills/ads/.venv/bin/claude-ads-core` (git-ignored; rebuild per session, below).
- Shared context: `.claude/product-marketing.md`.

## Remaining manual actions
1. **New session runtime:** the venv is not committed. In a new cloud session run:
   ```bash
   git clone --depth 1 --branch v3.0.0 https://github.com/AgriciDaniel/claude-ads /tmp/claude-ads && bash /tmp/claude-ads/install.sh --deps-only --skill-dir="$PWD/.claude/skills" --agent-dir="$PWD/.claude/agents"
   ```
   (or ask Claude to propose it as the environment setup script). Skills work without it; only the deterministic CLI needs it. Dry-run verified here (exit 0, "Would provision deps-only managed venv"); without `--agent-dir` it fails with "Unsafe ownership-manifest path".
2. **claude.ai Project "Mockers":** this session cannot reach it. The upload package is ready in `media-buying/dist/claude-ai/` (verified Claude Ads ZIP, four `mockers-*` ZIPs, context file, README). Uploading is a manual step.
3. **Meta Ads connector:** sign in from claude.ai connector settings (owner's authority required). Not done.

## Claude Ads CLI permission rules (21 Dec 2026)
- Added `.claude/settings.json` (committed). It allows the read-only `claude-ads-core` subcommands (math, diagnose, ingest-export, validate, score, portfolio, status, next, render, report, plus `--help` and `--version`) by relative and absolute path. It denies `cockpit` and `export-editor`.
- Project rules load only in a **trusted** workspace. A headless run in this cloud container ignored them ("workspace has not been trusted"). Accept the trust prompt once in an interactive Claude Code session in the repo. Then re-run behaviour test T05 to confirm the CLI runs without a prompt.
- The CLI binary lives in the git-ignored venv. Rebuild it each new session (command above) or the allowed path will not exist.
- **Update:** the folder was trusted in this container at the user's request. T05 then ran the CLI with no prompt, and `cockpit` was blocked.
- **Automatic venv rebuild:** `.claude/hooks/session-start.sh` (registered in `.claude/settings.json`) rebuilds the venv at the start of every cloud session, synchronously. It refuses to install if tag v3.0.0 no longer points at commit `dcb2de5c44cc9b46439b5c5216dc0e08735600d1`. The manual command above is now only a fallback.
- **Caveat:** like the permission rules, project hooks only run in a trusted workspace. Each new container needs the trust prompt accepted once, unless the cloud session trusts the repo itself.
