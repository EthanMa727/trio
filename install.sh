#!/bin/sh
# Install the Trio skill into ~/.claude/skills/trio/, or remove it with --remove.
# It copies three files and touches nothing else: no hooks, no settings, no rules.
set -eu
src="$(cd "$(dirname "$0")" && pwd)/skill"
dst="$HOME/.claude/skills/trio"
if [ "${1:-}" = "--remove" ]; then
  rm -rf "$dst"
  echo "removed $dst"
  exit 0
fi
mkdir -p "$dst"
for f in SKILL.md trio.py brief.md ask.md; do
  cp "$src/$f" "$dst/$f"
done
echo "installed SKILL.md, trio.py, brief.md and ask.md into $dst"
