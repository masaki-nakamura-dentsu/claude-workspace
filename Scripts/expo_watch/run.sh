#!/bin/zsh
# launchd から呼ぶラッパー(.zshenvのTEAMS_WEBHOOK_URLを読み込む)
# 9:00〜20:30 の30分おきに起動され、その日の成功マーカーがあれば何もしない(Macが9時に落ちていても後で追いつく)
source ~/.zshenv 2>/dev/null
export PATH="$HOME/.local/bin:/Library/Frameworks/Python.framework/Versions/Current/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
mkdir -p ~/expo_watch_logs
[ "$(date +%H)" -lt 9 ] && exit 0
DONE=~/expo_watch_logs/done_$(date +%Y%m%d)
[ -e "$DONE" ] && exit 0
perl -e 'alarm 900; exec @ARGV' python3 "$(dirname "$0")/expo_watch.py" >> ~/expo_watch_logs/launchd.log 2>&1 && touch "$DONE"
find ~/expo_watch_logs -name 'done_*' -mtime +7 -delete 2>/dev/null
