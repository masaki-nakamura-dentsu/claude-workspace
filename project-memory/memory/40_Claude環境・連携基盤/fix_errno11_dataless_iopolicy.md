---
name: fix_errno11_dataless_iopolicy
description: launchd常駐デーモンでOneDrive/GoogleDriveの未DLファイルがErrno 11(Resource deadlock avoided)で読めない問題の根本対策(setiopolicy_np)
metadata:
  type: project
---

**症状**: カレンダー/メール同期が launchd の sync_daemon 配下でだけ `OSError: [Errno 11] Resource deadlock avoided` になり、対話シェルで手動実行すると即成功。ペトが「カレンダー同期の失敗記録」として繰り返し報告していた(10/31, 11/2, 11/3, 11/5, 11/6, 11/7 ほか)。GoogleDrive上のFacebook取り込みフォルダ削除も同じErrnoで失敗していた。

**原因**: macOSは `IOPOL_TYPE_VFS_MATERIALIZE_DATALESS_FILES` がOFFのプロセスが未ダウンロード(dataless)ファイルを読むと EDEADLK を返す。対話シェルは既定ON(2)、デーモン配下はOFF扱い。

**対策(2026-11-07、個人Mac)**: `setiopolicy_np(3, 0, 2)`(ctypes)でプロセス単位ON。入れた場所: `~/SyncDaemon/sync_daemon.py`(子に継承)、`~/CalendarExport/sync_calendar_export.py`(モジュール先頭+子プロセス用コード_READ_CSV_CHILD)、`~/OutlookExport/sync_power_automate_export.py`(同_READ_TEXT_CHILD)。バックアップ `*_bak_20261107.py`。再起動後の初回サイクルで、これまで失敗していたGoogleDrive側削除が成功して効果を確認。カレンダーは次に新規スナップショットが来た時に自動で通るはず。
- ファイルはDropbox共有なので会社Macにも反映される。会社Mac側の `sync_daemon.py` にはまだ入っていない(スクリプト側には入っているので通常は足りる)。
- 再発したら、まず `getiopolicy_np(3,0)` と上記3か所を確認。手動実行 `python3 ~/CalendarExport/sync_calendar_export.py` は応急処置のまま使える。

関連: [[continuous_data_capture_setup]], [[muse_ai_boss_channel]]

**追記(2026-11-11 会社Mac)**: COMBINED.xlsx再構築(`~/CASExport/rebuild_cas_combined_actual.py`)も同根(OneDrive上への`wb.save`直書き中の seek で EDEADLK→2.3KBに切り詰め、11/4・11/9・11/11)。setiopolicy_np + ローカルtmpで読み書き→検証→copy(リトライ)+自動復元に変更。OneDriveのxlsxに openpyxl で直接 save しないこと。
