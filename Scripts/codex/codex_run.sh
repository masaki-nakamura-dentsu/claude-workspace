#!/bin/bash
# Codexに1発指示を出す共通口。使い方:
#   codex_run.sh <作業ディレクトリ> "<指示>" [画像ファイル...]
# 画像生成: 作業ディレクトリに保存するよう指示文に書く。出力は <dir>/ 配下 + ~/.codex/generated_images/<session>/ にも残る。
# 最終メッセージだけ stdout に出す（ログは <dir>/.codex_last.log）。
set -e
DIR="$1"; PROMPT="$2"; shift 2 || true
[ -z "$DIR" ] || [ -z "$PROMPT" ] && { echo "usage: $0 <dir> \"<prompt>\" [image...]"; exit 2; }
CODEX=$(command -v codex || ls -d "$HOME"/.vscode/extensions/openai.chatgpt-*/bin/macos-aarch64/codex 2>/dev/null | sort -V | tail -1)
[ -x "$CODEX" ] || { echo "codex not found"; exit 3; }
mkdir -p "$DIR"; cd "$DIR"
IMGS=(); for f in "$@"; do IMGS+=(-i "$f"); done
"$CODEX" exec --skip-git-repo-check -s workspace-write -o "$DIR/.codex_last_message.txt" "${IMGS[@]}" "$PROMPT" </dev/null >"$DIR/.codex_last.log" 2>&1 || { tail -20 "$DIR/.codex_last.log"; exit 1; }
cat "$DIR/.codex_last_message.txt"
