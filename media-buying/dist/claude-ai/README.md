# Upload package for the claude.ai Project "Mockers"

Built 21 Dec 2026. Uploading is a manual step: this Claude Code session cannot reach claude.ai Projects. Installing skills here does not sync them there.

| File | Upload where | Notes |
|---|---|---|
| `paid-ads-3.0.0-claude-ai-skill.zip` | Settings → Skills | Official Claude Ads v3.0.0 Markdown-only skill. SHA-256 matches the upstream `SHA256SUMS` (verified 21 Dec). Registers one skill, `ads`; start requests through it. No CLI in chat: use small inline tables. |
| `mockers-media-buying-director.zip` | Settings → Skills | Includes `ad_level_diagnostics.py` (stdlib; runs if code execution is on) |
| `mockers-profitability-analyst.zip` | Settings → Skills | Includes `profit_calc.py` (stdlib) |
| `mockers-creative-analyst.zip`, `mockers-egypt-market.zip` | Settings → Skills | Markdown only |
| `*-md-only.zip` | Settings → Skills | Use these instead if the uploader refuses `.py` files |
| `mockers-product-marketing-context.md` | Project knowledge | Shared brand context (copy of `.claude/product-marketing.md`) |

Also add to Project knowledge: `media-buying/mockers/MOCKERS_MARKETING_CONTEXT.md` and `MOCKERS_MARKETING_DECISION_REGISTER.md`. Do **not** upload anything from `media-buying/private/`.
Do not upload the 19 marketing-library skills one by one unless needed; their release ZIPs are on github.com/coreyhaines31/marketingskills/releases.

Verify: `sha256sum -c SHA256SUMS`
