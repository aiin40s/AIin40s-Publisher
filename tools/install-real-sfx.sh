#!/usr/bin/env bash
# Installs the real-sfx Claude Code skill (github.com/Clipwing/skills) and points it at our CC0 sound library
# (assets/sfx, built with tools/openverse_sfx.py). Safe to run again; run it at the start of a new session.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$HOME/.claude/skills/real-sfx"
TMP="$(mktemp -d)"
if [ ! -f "$DEST/SKILL.md" ]; then
  git clone -q --depth 1 https://github.com/Clipwing/skills.git "$TMP/clipwing"
  mkdir -p "$HOME/.claude/skills"
  cp -R "$TMP/clipwing/skills/real-sfx" "$DEST"
fi
rm -rf "$TMP"
cd "$DEST"
[ -f config.json ] || python3 scripts/setup.py init --library main="$REPO/assets/sfx" --uisfx --index
python3 scripts/setup.py check
