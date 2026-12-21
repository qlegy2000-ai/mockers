# Rollback and update procedure

## Backups taken
- User-level config before any change: session scratch `backup/root-claude-config-202612212000.tgz` (ephemeral; contained only the platform's `session-start-hook` skill). No user-level settings were modified.
- competitor-ad-spy original `SKILL.md`: session scratch `backup/competitor-ad-spy.SKILL.orig.md`; the original is also recoverable from upstream tag v2.0.0.
- Everything else is in Git: revert the commit that added `.claude/` and `media-buying/`.

## Rollback
| Component | Command |
|---|---|
| All new work | `git revert <commit>` on branch `claude/affectionate-hamilton-a2s1hb` |
| Claude Ads only | `bash uninstall.sh --target=claude` from the v3.0.0 checkout with the same `--skill-dir/--agent-dir` (uses the ownership manifest `.claude/skills/.paid-ads-claude.manifest.json`), or delete `ads`, `ads-*`, `.claude/agents/audit-*.md` |
| One marketing skill | delete `.claude/skills/<name>` |

## Tested versions
Claude Ads v3.0.0 (`dcb2de5`), marketingskills v2.14.64 (`90606af`), competitor-ad-spy v2.0.0 (`73a7654`), SkillSpector v2.14.0 (`507556b`).

## Safe upgrade
1. Read the upstream CHANGELOG. 2. Clone the new tag into a scratch review folder. 3. SkillSpector static scan; hand-review HIGH/CRITICAL and every new executable, hook or MCP file. 4. Claude Ads: `bash install.sh --source=local --skill-dir=… --agent-dir=… --dry-run`, then install; run `pytest` and `python3 -m pytest media-buying/tests`. 5. marketingskills: re-copy only the 19 listed skills, re-apply the `mkt-ads` rename. 6. competitor-ad-spy: re-apply the documented patch. 7. Update SKILL_INVENTORY.md and this file. Never pipe a remote installer into a shell.
