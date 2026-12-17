# 2026-11-04 Webhook本文の改行対応
Status: done
- teams_notify.py: 本文を改行区切りに変更(detailの改行保持)。NOTIFY_RULES.md更新
- ~/.zshenv の send_teams をpython3でJSON化する方式に変更(バックアップあり)
- 試験通知A(\n)/B(<br>)ともTeamsで改行表示を確認
