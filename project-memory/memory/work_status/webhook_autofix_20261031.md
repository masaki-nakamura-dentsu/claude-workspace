
## 2026-10-31 01:23 カレンダー同期停止 (calendar_snapshot_20261029/30 の6件 dataless)
- 手動再実行1回: 既読分は処理され calendar_events.json 更新(15381件)。6件は EDEADLK(Errno 11)で未処理(削除なし・次回再試行)。スクリプト変更なし。メール同期(20261030)と同じOneDrive dataless問題。
- Status: blocked (要ユーザー対応: OneDriveで該当CSVを「このデバイス上に常に保持」/OneDriveアプリ再起動 → 対話セッションで python3 sync_calendar_export.py)

## 2026-10-31 03:05 メール同期停止 (20261030153925394-577420.txt ほか2件 dataless)
- `open -g` → head で再DL → sync_power_automate_export.py 手動実行2回で2件とも追記・Inbox削除。スクリプト変更なし。
- 知見: 手動で `open -g` 後に `head -c` で1度読むと hydrate できる。夜間はOneDriveが再び dataless 化するため再発しうる。
- Status: done

## 2026-10-31 08:55 TimeTree日次チェック page.goto タイムアウト
- 原因: 一時的なネットワーク/サイト遅延(curlでは0.13秒で到達可、前日は成功)。スクリプト変更なし。
- 手動再実行1回で成功(レポート再生成、登録漏れ候補4日)。
- Status: done

## 2026-10-31 09:15 メール同期停止 (20261030203738076-921559.txt ほか2件 dataless)
- 全Inboxファイルに `open -g` → head で hydrate → sync_power_automate_export.py 手動実行1回で3件追記・Inbox削除。スクリプト変更なし。
- 夜間にOneDriveが再dataless化する再発パターン(同日03:05と同じ)。
- Status: done

## 2026-10-31 16:30 カレンダー同期停止 (20261031の6件ほか計12件 dataless)
- `open -g`+head で一部hydrate(dataless 12→6)したが、sync_calendar_export.py 手動実行は400秒超でハング(OneDrive File Provider応答待ち)。強制終了。スクリプト変更なし。
- Status: blocked (要ユーザー対応: OneDriveアプリ再起動→Calendarフォルダを「このデバイス上に常に保持」→対話セッションで python3 sync_calendar_export.py)
- 16:40 追記: dataless全件hydrate後に再実行→成功(13スナップショット処理、15421件、新規40/更新933)。Status: done。知見: open -g + head 後に少し待ち、dataless 0を確認してから同期すると通る。
