#!/bin/bash
# launchdから呼ぶ。平日朝にマークラインズ自動車ニュースdocxを作る。SharePoint格納は MLN_UPLOAD=1 のときだけ。土門さんTeams送信は MLN_TEAMS=1 のときだけ(~/.zshenv か plist)。
[ -f "$HOME/.zshenv" ] && source "$HOME/.zshenv"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
cd "$(dirname "$0")"; mkdir -p logs
ARGS=""; [ "${MLN_UPLOAD:-0}" = "1" ] && ARGS="--upload"
# Teams送信は MLN_TEAMS_FROM(YYYYMMDD)以降のみ。既定=20261214(12/11は本人・土門さん有給のため来週月曜から。2026-12-10 本人指示)
[ "${MLN_TEAMS:-0}" = "1" ] && [ "$(date +%Y%m%d)" -ge "${MLN_TEAMS_FROM:-20261214}" ] && ARGS="$ARGS --teams"
/usr/local/bin/python3 run_daily.py $ARGS >> "logs/run_$(date +%Y%m%d).log" 2>&1
