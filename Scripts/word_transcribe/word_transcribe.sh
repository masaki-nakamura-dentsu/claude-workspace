#!/bin/bash
# 使い方: word_transcribe.sh <音声.m4a> <出力JSON> [port=9226(会社Mac)/9231(個人Mac)]
# Word for the web(会社アカウントのbotブラウザ)の「トランスクリプト」で書き起こし、話者付きJSON [{time,spk,text}] を出力する。
set -e
IN="$1"; OUT="$2"; PORT="${3:-9226}"; DIR="$(cd "$(dirname "$0")" && pwd)"; TMP="$(mktemp -d)"
SZ=$(stat -f%z "$IN")
if [ "$SZ" -gt 48000000 ]; then  # CDPのsetFilesは50MB超不可 → 圧縮
  DUR=$(afinfo "$IN" | awk '/estimated duration/{print int($3)}'); BR=$(( 44000000*8/DUR )); [ $BR -gt 48000 ] && BR=48000
  afconvert "$IN" "$TMP/a.m4a" -f m4af -d aac@$([ $BR -le 32000 ] && echo 16000 || echo 24000) -b $BR -s 0; IN="$TMP/a.m4a"
fi
NODE_PATH="$HOME/.local/share/claude-playwright/node_modules" PORT=$PORT node "$DIR/word_transcribe.js" "$IN" "$OUT"
