# Obsidian hookのパス直書き修正

## 2026-10-30
Status: done
What: 会社Macで obsidian_daily_log.py hook が個人Mac絶対パスのため失敗→入力ブロック。settings.json の2 hookを `$HOME/*Dropbox/…` glob+exit 0 に変更。会社Macで復旧確認済み。再発防止を feedback_no_hardcoded_machine_paths に記録。
