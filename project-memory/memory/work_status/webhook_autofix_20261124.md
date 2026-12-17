# webhook_autofix 2026-11-24 週次AIダイジェスト
Status: done
- 通知: ModuleNotFoundError playwright (weekly_ai_digest.py, launchd com.nakamura.aiteamsdigest.backup, 8:03)。
- 原因: brew更新で /opt/homebrew/bin/python3 が 3.14→3.15 になり、playwrightは3.14側のみ導入済みだった。ログイン切れではない。
- 対応: `/opt/homebrew/bin/python3 -m pip install --break-system-packages playwright`(1.65.2)。import確認OK、9231ブラウザ稼働確認。launchctl kickstartで再実行1回(08:04開始、生成に5分超かかる)。
- 恒久知見: python3 が再度アップグレードされたら、playwright等を新しい版に入れ直す(launchd 4ジョブが /opt/homebrew/bin/python3 を使用)。
- 追記: 1回目の再実行は自己チャット探索中にTeamsタブが閉じ TargetClosedError(playwright導入後の別事象)。2回目の再実行は exit 0、stdout更新(08:14)で回復。
