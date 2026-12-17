#!/bin/bash
# launchd(毎週月曜9:00)から。最新月の国別ローデータを生成。
[ -f "$HOME/.zshenv" ] && source "$HOME/.zshenv"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
cd "$(dirname "$0")"; mkdir -p logs
python3 run_monthly.py >> "logs/run_$(date +%Y%m%d).log" 2>&1
