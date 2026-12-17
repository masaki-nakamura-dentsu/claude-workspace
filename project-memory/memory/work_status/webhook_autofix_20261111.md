
## 2026-11-11 09:08 COMBINED.xlsx自動更新(rebuild_cas_combined_actual.py) OneDrive EDEADLK(autofix)
Status: done(修正済み・再実行1回で回復)
- 原因: OneDrive上の GBC CAS実績+見込_COMBINED.xlsx へ openpyxl が保存中に Errno 11 (Resource deadlock avoided)。失敗でファイルが2.3KBに切り詰められていた(11/4と同種)。
- 対応: 切詰め品を Archive.../20260911_combined_rebuild/..._COMBINED_truncated_20261111.xlsx に退避→ 同フォルダの before_actual_rebuild.xlsx(zip検証OK)から復元→ スクリプト再実行1回で成功(Actual 6292行, 総粗利1,538,041,828)。出力zip検証OK(267KB)。スクリプト未変更。
- 恒久策(未実施): /tmpへ保存してからcopy、失敗時は自動復元。

## 2026-11-11 09:20 COMBINED根本対策(ユーザー依頼)
Status: done
- rebuild_cas_combined_actual.py: setiopolicy_np ON、COMBINEDをローカルtmpへコピーして読込、保存もtmp→zip/サイズ検証→OneDriveへcopy(5回リトライ)、失敗時は日付付きバックアップから自動復元、実行前に現行が壊れていれば中断。実行成功(6292行、267051B)。バックアップ *_bak_20261111.py。
- sync_sf_record_list.py にも setiopolicy_np を追加(save_safelyは既存)。
- KGIKPI権限同期の RA 403 は別件(未調査)。

## 2026-11-11 09:30 KGIKPI権限同期 RA 403(autofix)
Status: 要ユーザー対応
- 原因: SharePoint側(aicon用ブラウザ9228)のセッション切れ。09:27の再実行ログでも `SPセッション無効(currentuser 403)`。RoleAssignments 403は同根。変更なし(安全側)。
- 対応: スクリプト未変更・再実行せず(ログイン突破は不可)。ユーザーが9228ブラウザでSharePointに再ログイン後、`sync_folder_viewers.py`(--applyなしで差分確認→--apply)を実行。
