#!/bin/sh
# Install the Trio skill into ~/.claude/skills/trio/, or remove it with --remove.
# It copies the files named below and touches nothing else: no hooks, no settings, no rules.
set -eu
src="$(cd "$(dirname "$0")" && pwd)/skill"
dst="$HOME/.claude/skills/trio"
if [ "${1:-}" = "--remove" ]; then
  rm -rf "$dst"
  echo "removed $dst"
  exit 0
fi
mkdir -p "$dst"
files="SKILL.md work.md project.md brief.md vote.md ask.md research.md second.md seats.json trio.py quota.py"
for f in $files; do
  cp "$src/$f" "$dst/$f"
done
rm -f "$dst/run.md"  # Trio's own file until S2
echo "installed $files into $dst"
