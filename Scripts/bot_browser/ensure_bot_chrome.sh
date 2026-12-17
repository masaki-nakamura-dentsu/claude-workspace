#!/bin/bash
# Bot Chrome(CDP)の健全化: 応答しない/長期稼働(既定48時間以上)なら、同じプロファイルで再起動する(2026-11-02)。
# 背景: 9231(dentsu-work-bot)が3日連続稼働でハング(/json/versionは返るがWebSocketが無応答)。10/26・11/02に月次更新が落ちた。
# 使い方: ensure_bot_chrome.sh [port=9231] [profile=dentsu-work-bot] [--force]
#   --force: 稼働時間に関係なく再起動 / --check: 応答確認だけ(再起動しない。異常なら終了コード1)
# 再起動後、SSOのセッションCookieが失われてログインし直しになることがある(その場合は手動ログイン)。
set -u
PORT="${1:-9231}"; PROFILE="${2:-dentsu-work-bot}"; MODE="${3:-}"
MAX_HOURS="${MAX_HOURS:-48}"
PW="$HOME/.local/share/claude-playwright"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
DIR="$HOME/.chrome-profiles/$PROFILE"
HERE="$(cd "$(dirname "$0")" && pwd)"
NOTIFY="$HERE/../notify/teams_notify.py"
PY="${PY:-/Library/Frameworks/Python.framework/Versions/3.14/bin/python3}"
log() { echo "$(date '+%F %T') [$PORT] $*"; }

healthy() {
  curl -s -m 4 "http://localhost:$PORT/json/version" >/dev/null || return 1
  (cd "$PW" && NODE_PATH="$PW/node_modules" node -e "require('playwright').chromium.connectOverCDP('http://localhost:$PORT',{timeout:15000}).then(b=>{b.close();process.exit(0)}).catch(()=>process.exit(1))") 2>/dev/null
}
mainpid() { pgrep -f -- "remote-debugging-port=$PORT" | while read p; do ps -o command= -p "$p" | grep -q -- "--type=" || { echo "$p"; break; }; done; }

PID=$(mainpid); REASON=""
if [ "$MODE" = "--check" ]; then healthy; exit $?; fi
if [ -z "$PID" ]; then REASON="未起動"
elif ! healthy; then REASON="CDP無応答"
elif [ "$MODE" = "--force" ]; then REASON="手動指定"
else
  H=$(( $(ps -o etimes= -p "$PID" | tr -d ' ') / 3600 ))
  [ "$H" -ge "$MAX_HOURS" ] && REASON="稼働${H}時間" || { log "OK(稼働${H}時間)"; exit 0; }
fi
log "再起動: $REASON"
if [ -n "$PID" ]; then
  kill "$PID"; for i in $(seq 1 15); do kill -0 "$PID" 2>/dev/null || break; sleep 1; done
  kill -0 "$PID" 2>/dev/null && { kill -9 "$PID"; sleep 2; }
fi
mkdir -p "$DIR"
nohup "$CHROME" --remote-debugging-port="$PORT" --user-data-dir="$DIR" --lang=ja-JP \
  --window-position=-2500,-2500 --no-first-run --no-default-browser-check >/dev/null 2>&1 &
for i in $(seq 1 30); do curl -s -m 2 "http://localhost:$PORT/json/version" >/dev/null && break; sleep 1; done
if healthy; then
  log "再起動OK"
  [ "$REASON" = "未起動" ] || "$PY" "$NOTIFY" INFO "Botブラウザ" "$PORT 再起動($REASON)" --detail "profile=$PROFILE。ログインが切れた場合は手動で再ログイン" >/dev/null 2>&1 || true
else
  log "再起動後も無応答"
  "$PY" "$NOTIFY" WAIT "Botブラウザ" "$PORT 再起動失敗" --detail "profile=$PROFILE。手動確認が必要" >/dev/null 2>&1 || true
  exit 1
fi
