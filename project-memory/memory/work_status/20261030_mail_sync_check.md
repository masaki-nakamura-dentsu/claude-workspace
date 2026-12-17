# メール同期確認 (2026-10-30 23:xx)
Status: done
- メール: OneDrive Inboxの9件(10/30 17:47〜)がdeadlockで未取込 → `open -g`で再DL促進→手動同期で9件追記。
- カレンダー: sync_calendar_export.py の `_READ_CSV_CHILD` 定義が10/13の編集で欠落しNameError → 復元(bak_20261030あり)、手動実行で更新。
- 再発時: Inboxのファイルが読めなければ `open -g` で取得を促す。
