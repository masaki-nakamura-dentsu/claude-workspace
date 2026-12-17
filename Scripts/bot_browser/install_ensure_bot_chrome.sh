#!/bin/bash
# 個人Macで1回実行: 平日8:50にensure_bot_chrome.sh(9231)を回すlaunchdを登録する。
set -e
D="$(cd "$(dirname "$0")" && pwd)"; L=com.nakamura.botchrome9231; P="$HOME/Library/LaunchAgents/$L.plist"
mkdir -p "$HOME/Library/Logs"
{ echo '<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd"><plist version="1.0"><dict>'
  echo "<key>Label</key><string>$L</string>"
  echo "<key>ProgramArguments</key><array><string>/bin/bash</string><string>$D/ensure_bot_chrome.sh</string><string>9231</string><string>dentsu-work-bot</string></array>"
  echo '<key>EnvironmentVariables</key><dict><key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string></dict>'
  echo '<key>StartCalendarInterval</key><array>'
  for w in 1 2 3 4 5; do echo "<dict><key>Weekday</key><integer>$w</integer><key>Hour</key><integer>8</integer><key>Minute</key><integer>50</integer></dict>"; done
  echo '</array>'
  echo "<key>StandardOutPath</key><string>$HOME/Library/Logs/botchrome9231.log</string><key>StandardErrorPath</key><string>$HOME/Library/Logs/botchrome9231.log</string>"
  echo '</dict></plist>'; } > "$P"
launchctl bootout "gui/$(id -u)/$L" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$P"
echo "登録しました: $L(平日8:50)"
