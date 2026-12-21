#!/bin/bash
# Rebuild the git-ignored Claude Ads CLI venv (claude-ads-core v3.0.0) in cloud sessions.
# Installs only the runtime dependencies; it does not overwrite the committed skill files.
set -euo pipefail

if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

cd "${CLAUDE_PROJECT_DIR:-.}"

TAG=v3.0.0
COMMIT=dcb2de5c44cc9b46439b5c5216dc0e08735600d1
VENV=.claude/skills/ads/.venv
hashes="$VENV/.session-start.sha256"

# Skip when the venv exists, works, and this script has not changed since it was built.
if sha256sum --check --status "$hashes" 2>/dev/null \
  && "$VENV/bin/claude-ads-core" --version >/dev/null 2>&1; then
  exit 0
fi
rm -f "$hashes"

src="$(mktemp -d)"
trap 'rm -rf "$src"' EXIT
git clone --quiet --depth 1 --branch "$TAG" https://github.com/AgriciDaniel/claude-ads "$src/claude-ads" 2>/dev/null
actual="$(git -C "$src/claude-ads" rev-parse HEAD)"
if [ "$actual" != "$COMMIT" ]; then
  echo "session-start: claude-ads $TAG resolves to $actual, expected $COMMIT; not installing" >&2
  exit 1
fi

bash "$src/claude-ads/install.sh" --deps-only \
  --skill-dir="$PWD/.claude/skills" --agent-dir="$PWD/.claude/agents" >&2

"$VENV/bin/claude-ads-core" --version >/dev/null
sha256sum .claude/hooks/session-start.sh > "$hashes"
