#!/bin/bash
# .claude-sync/skills/ の各スキルを ~/.claude/skills/ へシンボリックリンクする(どのMacでも実行可・冪等)
# 使い方: bash install_skills.sh
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
SK="$HERE/../skills"
mkdir -p "$HOME/.claude/skills"
for d in "$SK"/*/; do
  n=$(basename "$d")
  [ -f "$d/SKILL.md" ] || continue
  t="$HOME/.claude/skills/$n"
  if [ -e "$t" ] && [ ! -L "$t" ]; then echo "SKIP $n (実体があるため触らない)"; continue; fi
  ln -sfn "${d%/}" "$t" && echo "link $n"
done
