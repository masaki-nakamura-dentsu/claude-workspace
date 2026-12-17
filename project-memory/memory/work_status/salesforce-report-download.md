# Salesforceレポート自動ダウンロード

## 2026-09-10T12:53
Status: done
What: 外出前の依頼で会社Mac側パイプライン(reports_pipeline/download_all_reports.py)を前倒し手動実行。直後に定時実行(launchd 11:15)と同時に走り、共有ブラウザの奪い合いで定時側が0バイトファイルを14件量産する事故発生。原因を特定し、(1)プロセス排他ロック、(2)`--scheduled`フラグ+前倒し実行済みスロットのスキップ判定、(3)手動実行時はTeams確認3分待ちを省略、を実装。plist(`com.nakamura.sfreportspipeline.plist`)に`--scheduled`追加・reload済み。retry_1300/1815_if_missed.pyも`--scheduled --slot`付きで呼ぶよう修正。本日分の0バイトファイル42件を削除。さらに`~/Downloads`に自動化由来の副次コピー72件(約18MB、6-9月分)が蓄積していたのを発見・削除し、根本原因(Playwrightのdownload.save_as()はブラウザ既定保存先の元ファイルを消さない)を`download.delete()`追加で解消(download_all_reports.py/download_step1_export.py/download_step2_enter_code.pyの全save_as箇所)。個人Mac側(reports_pipeline_personal/)への同等移植をpersonal_mac_inboxにtask-004として投入済み(pending)。
Next: 次回16:45定時実行でスキップ判定/確認省略ロジックの実地検証。個人Mac側task-004の実施待ち。

## 2026-09-10T13:10
Status: done
What: ユーザーから「task end」と終了指示。プロジェクトメモリ(sf_reports_qbr_download_automation.md、MEMORY.md)に本日の事故原因・3修正・~/Downloads根本修正の詳細を記録済み。
Next: —

## 2026-09-11T17:05
Status: done
What: ユーザーから「夕方の定時ダウンロードがキャンセルされた」と報告。ログ調査で09-10導入のスロットスキップ判定に恒久バグを発見: `SLOT_DEFS`の16:45枠が「11:15以降にファイルがあれば実行済み」を見ていたため、11:15枠自身や13:00補助リトライの成功ファイルまで「16:45枠は完了済み」と誤検知し、タイミングが合うと16:45定時実行(および18:15補助リトライも同じ判定を通るため道連れ)が必ずスキップされる設計ミスだった(2026-09-11は11:15枠が一部失敗→13:00補助リトライがフル再実行→その成功ファイルのせいで16:45定時が誤スキップ、という実例で顕在化)。`download_all_reports.py`を修正: mtime時間窓による推測をやめ、`slot_state.json`にスロット単位の完了を明示記録する方式(`mark_slot_done`/`already_done_for_slot`書き換え)に変更、スロット間の混同を構造的に解消。構文チェック後、本日分の夕方データを手動フル実行で取得(18/18成功、17:00:25完了)。個人Mac側(reports_pipeline_personal/)は元々この時間窓ロジックを移植していない(未確認)ため今回の対象外。
Next: 次回以降の16:45定時実行/18:15補助リトライで新ロジックの実地検証。個人Mac側に同種のスロット判定ロジックがあれば同じ問題がないか確認要。

## 2026-09-30T15:10
Status: done
What: ユーザーから「~/Downloadsにダウンロードファイルが溜まっている」と相談。調査の結果、2026-09-14に解消済みとしていた~/Downloads蓄積バグが異常系で再発していたと判明: 今朝11:15枠が18本全滅(「ファイルが空です」)したログの裏で、~/Downloadsに59件・約8.9MB(2026-09-16〜09-30分)の**中身は正常な**xlsxが残留していた。真因は(1)`download.save_as(dest)`がブラウザの書き込み完了を待たずに0バイトの不完全コピーをdestへ作るタイミング問題(connect_over_cdp特有、2026-09-09に「Chromeがキャンセルした」と推定していたのは誤りと判明)、(2)その失敗を検知した後の`download.delete()`が例外を出さないままブラウザ側の実ファイルを実際には削除できていなかったこと、の合わせ技。`download_all_reports.py`の`finalize_download()`を修正し、検証失敗時は~/Downloads上のフォールバックファイルを確認して有効なら救済・複製し、いずれの経路でも直接`unlink()`で確実に後始末する2段構えに変更(モック単体テストで両分岐を検証済み、構文チェックOK)。残留59件は内容検証・ユーザー承認の上で削除。詳細はsf_reports_qbr_download_automation.mdに追記済み。
Next: 次回11:15/16:45定時実行で救済ロジックの実地検証。個人Mac側(reports_pipeline_personal/)・業況見通し用(download_step1_export.py等)への同等修正移植は未実施。
