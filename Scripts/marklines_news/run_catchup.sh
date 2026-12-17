#!/bin/bash
# ログイン/再起動時(launchd RunAtLoad)に呼ぶ取りこぼし補完。平日の8:30〜18:00に、当日のdocxが未作成で、実行中でもなければ run_daily.sh を実行する。
# 8:30に起動していなくても(再起動・スリープ・ログアウト)、立ち上がり後に当日分を作って送る。aicon(9229)ブラウザの起動を最大10分待つ。
cd "$(dirname "$0")"; mkdir -p logs; L="logs/catchup_$(date +%Y%m%d).log"
exec >> "$L" 2>&1
echo "[$(date +%H:%M:%S)] catchup起動"
[ "$(date +%u)" -le 5 ] || { echo "休日のため何もしない"; exit 0; }
HM=$(date +%H%M); { [ "$HM" -ge 0830 ] && [ "$HM" -le 1800 ]; } || { echo "時間外($HM)のため何もしない(8:30分は通常のlaunchdが実行)"; exit 0; }
OUT="$HOME/dentsuDropbox Dropbox/中村正樹/Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/06_自動車担当社ポータル/02_日次ニュース出力/$(date +%Y%m%d) APAC 自動車ニュース.docx"
[ -f "$OUT" ] && { echo "当日分は作成済み"; exit 0; }
pgrep -f "run_daily.py" >/dev/null && { echo "実行中のため何もしない"; exit 0; }
for i in $(seq 1 60); do curl -s -m 3 http://127.0.0.1:9229/json/version >/dev/null && break; sleep 10; done
curl -s -m 3 http://127.0.0.1:9229/json/version >/dev/null || { echo "aiconブラウザが起動せず中止"; source ../notify/teams_notify.sh; notify_teams ERROR "自動車ニュース" "補完実行できず" "aiconブラウザが10分待っても起動しませんでした"; exit 1; }
echo "run_daily.sh を実行"; bash ./run_daily.sh; echo "[$(date +%H:%M:%S)] 終了"
