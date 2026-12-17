
## 2026-11-03 04:11 メール同期停止(autofix, sync_power_automate_export.py)
Status: pending-user
- 原因: OneDrive dataless txt(20261102162632499-58638.txt)がheadlessからhydrateできない(11/02 21:11件と同根、EDEADLK)。
- 対応: 既知・記録済みのため調査のみ。スクリプト無編集・再実行なし。
- ユーザー対応: 対話ターミナルで `cd ~/OutlookExport && python3 sync_power_automate_export.py`。確認: parsed_emails.jsonl の更新時刻が更新される。

## 2026-11-03 10:50 メール同期停止(autofix, sync_power_automate_export.py)
Status: pending-user
- 原因: 同根(OneDrive dataless txt 20261102230758980-343022.txt等がheadlessからhydrate不可)。parsed_emails.jsonlは11/02 19:19から更新なし。
- 対応: catでDL試行1回のみ。スクリプト無編集。
- ユーザー対応: 対話ターミナルで `cd ~/OutlookExport && python3 sync_power_automate_export.py`。確認: parsed_emails.jsonl更新時刻が現在に近づく。

## 2026-11-03 10:55 Salesforce QBR DL(個人Mac) connectOverCDP Timeout(autofix)
Status: done(誤検知寄り・一過性)
- 状況: 10:53のsfpersonalfailover実行でconnectOverCDPが30秒タイムアウト(ws接続まで成功)。直前10:32-10:33に再ログイン&failover再開したばかり。9231のChromeはその後json/listに正常応答(YouTubeタブ多数+Salesforce本人確認(Toopher)ページ残存でブラウザ負荷が高い可能性)。pipeline.lock無し・プロセス残無し。
- 対応: スクリプト無編集・再実行なし。20分おきのfailoverが自動再試行する。連続して出る場合はYouTubeタブ整理/9231再起動を検討。

## 2026-11-03 12:35 Salesforce QBR DL(個人Mac) 9回再試行で17本未取得(autofix)
Status: pending-user
- 原因: 9231(dentsu-work-bot)のSalesforce/MyApps SSOセッション切れ(pipeline_log: SSOセッション切れを検知→中止)。01:53Zのみ connectOverCDP Timeout。12:21に別セッションが起動引数へ --profile-directory="Profile 1" を追加済み(bak有)。9231のタブは現在Salesforceホーム表示。
- 対応: 調査のみ。再実行はautofix環境でnodeモジュール解決エラー(MODULE_NOT_FOUND、環境差)になり未検証。スクリプト無編集。
- ユーザー対応: 9231のChromeでSalesforceに再ログイン(Authenticator承認)。その後 `cd ~/SalesforceExport/reports_pipeline_personal && node download_all_reports.js --retry-missing 00O7F00000Ay7SqUAJ ...` または failover_state.json の attempt_count を0にして次ポーリングを待つ。確認: failover_log.txt に「欠けなし」相当/pipeline_logに ✅ が並ぶ。

## 2026-11-03 15:30 カレンダー同期停止(autofix, sync_calendar_export.py)
Status: pending-user
- 原因: OneDrive File Providerのdataless CSV(calendar_snapshot_20261103040035_0.csv ほか6本、11/03 13:00投入)がheadlessからhydrate不可。cat試行1回で「Resource deadlock avoided」(メール同期と同根)。calendar_events.jsonは11/02 14:14から更新なし。
- 対応: 調査のみ。スクリプト無編集・再実行なし。
- ユーザー対応: 対話ターミナルで `cd ~/CalendarExport && python3 sync_calendar_export.py`。確認: calendar_events.json の更新時刻が現在に近づき、.sync_failure_state.json が {} になる。

## 2026-11-03 17:35 Salesforce QBR DL(個人Mac) connectOverCDP Timeout(autofix)
Status: done(誤検知寄り・一過性)
- 状況: 17:35のパイプラインでconnectOverCDPが30秒タイムアウト(ws接続まで成功)。ただし同日13:05に18/18成功済み。9231は17:35時点でLISTEN・/json/version正常応答。
- 対応: スクリプト無編集・再実行なし。次回定期実行で自動再試行。連続する場合は9231のタブ整理/再起動を検討。
