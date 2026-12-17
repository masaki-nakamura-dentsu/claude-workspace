# Salesforceレポート個人Macフェイルオーバーパイプライン構築

## 2026-09-06T00:55:00Z
Status: done
What: ユーザーからSalesforceレポートURL5件の自動ダウンロード追加依頼。既存の会社Mac(d14461)QBRパイプライン(`~/SalesforceExport/reports_pipeline/reports_config.py`)と照合し、4件は登録済み・1件(`00O7F00000Ayt1TUAR`「（QBR集計用）月別_設定利益（仕掛）_v2.1」)が新規と判明。続けてユーザーから「会社Macが動いていない場合は個人Macでも実行したい」との追加依頼があり、個人Mac(ICPTokyo2022)側に新規フェイルオーバー環境`~/SalesforceExport/reports_pipeline_personal/`を構築(`reports_config.js`/`download_all_reports.js`/`failover_check.js`/`run_failover_check.sh`)。共有ブラウザ(port 9227)経由でSalesforce Authenticator承認フローを含め9レポート全件を実機テストして成功を確認。launchd(`com.nakamura.sfpersonalfailover.plist`、20分間隔ポーリング)を登録し、会社Mac定時実行(平日11:15/16:45)から30分の猶予後、保存先Dropboxフォルダの最新ファイル日時をチェックして未実行なら個人Macが代行する仕組みを構築・動作確認済み。
Next: 次回平日の会社Mac定時実行(11:15/16:45)後、正常に「既に完了済み」判定でスキップされるか、および実際に会社Macが止まっていた場合に正しくフェイルオーバー実行されるかを`failover_log.txt`で継続観察。

## 2026-09-10T18:00
Status: in progress
What: セッション開始時にpersonal_mac_inbox.mdのtask-004(pending、会社Mac側の同時実行事故対策の移植)を自動検知、Statusをin_progressに更新。実装(プロセス排他ロック/前倒しスキップ確認/手動実行時のTeams確認省略/download.delete()追加)をバックグラウンドagentに委託し実行中。
Next: agent完了後、変更内容を確認しinboxのResultに記入、Statusをdoneに更新。

## 2026-09-10T18:15
Status: done
What: task-004完了。プロセス排他ロック(pipeline.lock)、Teams確認省略(--from-followerフラグ)、download.delete()追加、~/Downloads蓄積ファイル削除を実装・テスト済み。前倒しスキップ判定は既存実装で対応済みと確認。inboxのStatus/Resultを更新済み。
Next: 次回定時実行(平日11:15/16:45)での実地検証待ち。

## 2026-11-03T12:50
Status: done
What: 9231がGmailプロファイル(Profile 12)で開いていたのが補完失敗の原因と判明。起動コマンドに`--profile-directory="Profile 1"`(dentsu)を追加しLocal StateのPrivate last_usedも変更。9231をProfile 1で再起動しOutlook/Power Automateのタブ表示を確認。次回20分周期でSSOが通るか未確認。
Next: 次回のlaunchd_stdout.logでSSO判定を確認。通らなければ9231のProfile 1でSalesforceに手動ログインしてもらう。

## 2026-11-03T12:40
Status: in progress
What: Profile 1(dentsu)で補完を手動実行し、欠けていた17本のうち16本を取得(SSOは通った)。12:34の定時実行は試行上限9回で停止していたため、failover_state.jsonのattempt_count/last_handled_slotをリセットして実行(バックアップ failover_state.json.bak_20261103)。残り1本「（設定突合用）SF案件リスト」は「Target page ... has been closed」で3回失敗(10:23JSTは「レポートビルダーのiframeが見つかりません」で失敗していた別の原因)。
Next: 20分後の定時実行で残り1本の補完を確認。失敗が続くなら、SF案件リストのレポート画面固有の問題として調べる。

## 2026-11-03T12:45
Status: done
What: 残り1本「（設定突合用）SF案件リスト」の失敗原因は並列ダウンロード(CONCURRENCY=3)と判断。会社Mac版(Python)は逐次実行で、個人Mac版Nodeだけが並列化していた(9/8に導入、並列度5では`Target page ... closed`が出ると同セッションで記録済み、10/9にもSF案件リストだけ3回失敗)。`download_all_reports.js`の`CONCURRENCY`を1に変更(バックアップ`_bak_20261103_02.js`)、単体実行で成功(約15秒、時間の問題ではなかった)。これで当日分17本が揃った。
Next: 以後の定時/補完実行は逐次(所要時間は並列比で約30〜40%増)。会社Mac側と同じ挙動。

## 2026-11-03T13:05
Status: done
What: 並列ダウンロードの失敗原因を特定し、並列のまま確実に取れる方式に修正(`download_all_reports.js`、バックアップ `_bak_20261103_03.js`)。検証は作業用の複製(保存先=scratchpad/conc_test/out、Teams通知なし、本番Dropbox無影響)で18本×複数回。
- 現状(並列3・再試行なし): 8/18 → 失敗は全て`Target page ... closed`。失敗タブは他レポートのDL成功の約0.2〜0.5秒後に閉じられていた。
- 原因1: エクスポート後の新タブ待ちが`context.waitForEvent('page')`(ブラウザ全体)だった。→`page.waitForEvent('popup')`に限定。8/18→17/18, 16/18(まだ不安定)。
- 原因2: エクスポート操作(クリック〜保存)の同時実行。`download.delete()`をやめる/タブを閉じない、は無効。エクスポート操作だけmutexで1本ずつ→並列5で18/18×2(約90秒)。
- 固定待ち(0.5+1.5秒)を「確認ボタンが出たら進む」に変更→18/18×3回、約67秒(逐次は約169秒、並列3で再試行込みは約100〜120秒)。0バイト無し。
- 本番反映: CONCURRENCY=5、mutex、popup限定、待ち方変更。
Next: 次回定時(平日11:15/16:45会社Mac実行後のフェイルオーバー)または手動実行で本番の実地確認。失敗が出たらmutexの範囲(例: DL保存後まで)を再検討。

## 2026-11-03T13:10
Status: done
What: 並列修正の本番実地確認。手動実行(`node download_all_reports.js`、Teams確認なし)で18/18成功、74秒、0バイトなし。続けて会社Mac向けに別タスク `task-sf-parallel` を company_mac_inbox.md に投入(Status: pending)。会社Mac版Python(逐次)へ、popup限定・エクスポート排他・確認ボタン待ち・並列5を移植し、検証用複製で18/18×3回→本番反映の手順を記載。Gmail取得の task-gmail-cli とは別タスク。
Next: 会社Macで `task-sf-parallel` の実行許可と結果(Result欄)を確認。個人Macは並列5の定時運用で、失敗が出たらmutex範囲を再検討。
